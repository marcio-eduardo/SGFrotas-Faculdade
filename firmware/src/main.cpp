#include <Arduino.h>
#include <WiFi.h>
#include <Wire.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>
#include <DHT.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <math.h>

#if __has_include("config.h")
#include "config.h"
#endif

#ifndef WIFI_SSID
#define WIFI_SSID "Wokwi-GUEST"
#endif

#ifndef WIFI_PASSWORD
#define WIFI_PASSWORD ""
#endif

#ifndef MQTT_BROKER
#define MQTT_BROKER "broker.hivemq.com"
#endif

#ifndef MQTT_PORT
#define MQTT_PORT 1883
#endif

#ifndef MQTT_USER
#define MQTT_USER ""
#endif

#ifndef MQTT_PASSWORD
#define MQTT_PASSWORD ""
#endif

#ifndef DEVICE_ID
#define DEVICE_ID "esp32-vlc0a01"
#endif

#ifndef VEHICLE_PLATE
#define VEHICLE_PLATE "VLC0A01"
#endif

#ifndef MQTT_PREFIX
#define MQTT_PREFIX "sgfrotas/iot/velocetech"
#endif

#ifndef TELEMETRY_INTERVAL_MS
#define TELEMETRY_INTERVAL_MS 3000UL
#endif

// GPIO pin assignments
constexpr uint8_t PIN_DHT = 15;
constexpr uint8_t DHT_TYPE = DHT22;
constexpr uint8_t PIN_TRIG = 5;
constexpr uint8_t PIN_ECHO = 18;
constexpr uint8_t PIN_POT_SPEED = 34;
constexpr uint8_t PIN_POT_BATTERY = 35;
constexpr uint8_t PIN_IMPACT_BTN = 19;
constexpr uint8_t PIN_BUZZER = 25;
constexpr uint8_t PIN_RELAY_LOCK = 26;
constexpr uint8_t PIN_LED_LOCK = 27;
constexpr uint8_t PIN_LED_MQTT = 14;
constexpr uint8_t PIN_I2C_SDA = 21;
constexpr uint8_t PIN_I2C_SCL = 22;

constexpr uint8_t OLED_WIDTH = 128;
constexpr uint8_t OLED_HEIGHT = 64;
constexpr uint8_t OLED_I2C_ADDR = 0x3C;

// Failsafe thresholds
constexpr float SPEED_LIMIT_KMH = 110.0f;
constexpr float TEMP_LIMIT_C = 95.0f;
constexpr float OBSTACLE_MIN_CM = 25.0f;

// Non-blocking intervals
constexpr unsigned long WIFI_RETRY_MS = 5000UL;
constexpr unsigned long MQTT_RETRY_MS = 5000UL;
constexpr unsigned long SENSOR_FAST_POLL_MS = 250UL;
constexpr unsigned long DHT_POLL_MS = 2000UL;
constexpr unsigned long OLED_REFRESH_MS = 500UL;
constexpr unsigned long BUZZER_PULSE_MS = 300UL;
constexpr unsigned long IMPACT_DEBOUNCE_MS = 50UL;
constexpr unsigned long IMPACT_LATCH_MS = 10000UL;

struct TelemetryState {
  float speedKmh = 0.0f;
  float temperatureC = 25.0f;
  float humidityPct = 50.0f;
  float distanceCm = 100.0f;
  float batteryV = 12.6f;
  bool impactDetected = false;
};

WiFiClient wifiClient;
PubSubClient mqttClient(wifiClient);
DHT dht(PIN_DHT, DHT_TYPE);
Adafruit_SSD1306 display(OLED_WIDTH, OLED_HEIGHT, &Wire, -1);

TelemetryState telemetry;
bool oledReady = false;
bool ignitionLocked = false;
bool remoteBuzzerActive = false;
bool failsafeActive = false;
bool buzzerToneOn = false;

int lastButtonReading = HIGH;
int debouncedButtonState = HIGH;
unsigned long lastDebounceMs = 0;
unsigned long impactLatchUntilMs = 0;

unsigned long lastWifiAttemptMs = 0;
unsigned long lastMqttAttemptMs = 0;
unsigned long lastFastPollMs = 0;
unsigned long lastDhtPollMs = 0;
unsigned long lastTelemetryMs = 0;
unsigned long lastOledRefreshMs = 0;
unsigned long lastBuzzerToggleMs = 0;

char topicTelemetry[96];
char topicStatus[96];
char topicCommands[96];
char topicAck[96];
char statusOnlinePayload[128];
char statusOfflinePayload[128];

void buildMqttMetadata() {
  snprintf(topicTelemetry, sizeof(topicTelemetry), "%s/veiculos/%s/telemetria", MQTT_PREFIX, VEHICLE_PLATE);
  snprintf(topicStatus, sizeof(topicStatus), "%s/veiculos/%s/status", MQTT_PREFIX, VEHICLE_PLATE);
  snprintf(topicCommands, sizeof(topicCommands), "%s/veiculos/%s/comandos", MQTT_PREFIX, VEHICLE_PLATE);
  snprintf(topicAck, sizeof(topicAck), "%s/veiculos/%s/ack", MQTT_PREFIX, VEHICLE_PLATE);

  snprintf(statusOnlinePayload, sizeof(statusOnlinePayload),
           "{\"device_id\":\"%s\",\"placa\":\"%s\",\"status\":\"online\"}",
           DEVICE_ID, VEHICLE_PLATE);
  snprintf(statusOfflinePayload, sizeof(statusOfflinePayload),
           "{\"device_id\":\"%s\",\"placa\":\"%s\",\"status\":\"offline\"}",
           DEVICE_ID, VEHICLE_PLATE);
}

bool isBuzzerActive() {
  return remoteBuzzerActive || failsafeActive;
}

void applyActuators() {
  digitalWrite(PIN_RELAY_LOCK, ignitionLocked ? HIGH : LOW);
  digitalWrite(PIN_LED_LOCK, ignitionLocked ? HIGH : LOW);
  digitalWrite(PIN_LED_MQTT, mqttClient.connected() ? HIGH : LOW);
}

void updateFailsafe() {
  failsafeActive = (telemetry.speedKmh > SPEED_LIMIT_KMH) ||
                   (telemetry.temperatureC > TEMP_LIMIT_C) ||
                   (telemetry.distanceCm < OBSTACLE_MIN_CM) ||
                   telemetry.impactDetected;
}

void updateBuzzer(unsigned long now) {
  if (!isBuzzerActive()) {
    if (buzzerToneOn) {
      noTone(PIN_BUZZER);
      buzzerToneOn = false;
    }
    return;
  }

  if (now - lastBuzzerToggleMs >= BUZZER_PULSE_MS) {
    lastBuzzerToggleMs = now;
    buzzerToneOn = !buzzerToneOn;
    if (buzzerToneOn) {
      tone(PIN_BUZZER, 2000);
    } else {
      noTone(PIN_BUZZER);
    }
  }
}

void updateImpactButton(unsigned long now) {
  int reading = digitalRead(PIN_IMPACT_BTN);
  if (reading != lastButtonReading) {
    lastDebounceMs = now;
    lastButtonReading = reading;
  }

  if (now - lastDebounceMs >= IMPACT_DEBOUNCE_MS) {
    debouncedButtonState = reading;
  }

  if (debouncedButtonState == LOW) {
    telemetry.impactDetected = true;
    impactLatchUntilMs = now + IMPACT_LATCH_MS;
  } else if (telemetry.impactDetected && static_cast<long>(now - impactLatchUntilMs) >= 0) {
    telemetry.impactDetected = false;
  }
}

float readSpeedKmh() {
  int raw = analogRead(PIN_POT_SPEED);
  float kmh = (static_cast<float>(raw) / 4095.0f) * 140.0f;
  return roundf(kmh * 10.0f) / 10.0f;
}

float readBatteryVolts() {
  int raw = analogRead(PIN_POT_BATTERY);
  float volts = 10.5f + (static_cast<float>(raw) / 4095.0f) * (14.4f - 10.5f);
  return roundf(volts * 100.0f) / 100.0f;
}

float readDistanceCm() {
  digitalWrite(PIN_TRIG, LOW);
  delayMicroseconds(2);
  digitalWrite(PIN_TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(PIN_TRIG, LOW);

  unsigned long durationUs = pulseIn(PIN_ECHO, HIGH, 30000UL);
  if (durationUs == 0) {
    return 400.0f;
  }
  float distance = (static_cast<float>(durationUs) * 0.0343f) * 0.5f;
  return roundf(distance * 10.0f) / 10.0f;
}

void readSensors(unsigned long now) {
  updateImpactButton(now);

  if (now - lastFastPollMs >= SENSOR_FAST_POLL_MS) {
    lastFastPollMs = now;
    telemetry.speedKmh = readSpeedKmh();
    telemetry.batteryV = readBatteryVolts();
    telemetry.distanceCm = readDistanceCm();
  }

  if (now - lastDhtPollMs >= DHT_POLL_MS) {
    lastDhtPollMs = now;
    float temp = dht.readTemperature();
    float hum = dht.readHumidity();
    if (!isnan(temp)) {
      telemetry.temperatureC = roundf(temp * 10.0f) / 10.0f;
    }
    if (!isnan(hum)) {
      telemetry.humidityPct = roundf(hum * 10.0f) / 10.0f;
    }
  }

  updateFailsafe();
}

void publishAck(const char* commandId, const char* action, bool executed) {
  if (!mqttClient.connected()) {
    return;
  }

  JsonDocument doc;
  doc["comando_id"] = commandId;
  doc["device_id"] = DEVICE_ID;
  doc["placa"] = VEHICLE_PLATE;
  doc["acao"] = action;
  doc["executado"] = executed;
  doc["ignicao_bloqueada"] = ignitionLocked;
  doc["buzzer_ativo"] = isBuzzerActive();

  char payload[256];
  size_t len = serializeJson(doc, payload, sizeof(payload));
  if (len > 0) {
    mqttClient.publish(topicAck, payload, false);
    Serial.printf("[MQTT ACK] %s\n", payload);
  }
}

void onMqttMessage(char* topic, byte* payload, unsigned int length) {
  Serial.printf("[MQTT CMD] Topic: %s | Bytes: %u\n", topic, length);

  JsonDocument doc;
  DeserializationError err = deserializeJson(doc, payload, length);
  if (err) {
    Serial.printf("[MQTT CMD] JSON parse error: %s\n", err.c_str());
    return;
  }

  String commandId = doc["comando_id"].isNull() ? "" : doc["comando_id"].as<String>();
  const char* action = doc["acao"] | "";
  bool executed = true;

  if (strcmp(action, "BLOQUEAR_IGNICAO") == 0) {
    ignitionLocked = true;
  } else if (strcmp(action, "LIBERAR_IGNICAO") == 0) {
    ignitionLocked = false;
  } else if (strcmp(action, "ATIVAR_BUZZER") == 0) {
    remoteBuzzerActive = true;
  } else if (strcmp(action, "DESATIVAR_BUZZER") == 0) {
    remoteBuzzerActive = false;
  } else if (strcmp(action, "PING") == 0) {
    // Health check command; responds with current actuator state
  } else {
    executed = false;
  }

  applyActuators();
  publishAck(commandId.c_str(), action, executed);
}

void maintainWifi(unsigned long now) {
  if (WiFi.status() == WL_CONNECTED) {
    return;
  }

  if (now - lastWifiAttemptMs < WIFI_RETRY_MS) {
    return;
  }

  lastWifiAttemptMs = now;
  Serial.printf("[WiFi] Connecting to %s...\n", WIFI_SSID);
  WiFi.disconnect(false);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
}

void maintainMqtt(unsigned long now) {
  if (WiFi.status() != WL_CONNECTED) {
    applyActuators();
    return;
  }

  if (mqttClient.connected()) {
    mqttClient.loop();
    applyActuators();
    return;
  }

  applyActuators();
  if (now - lastMqttAttemptMs < MQTT_RETRY_MS) {
    return;
  }

  lastMqttAttemptMs = now;
  char clientId[48];
  snprintf(clientId, sizeof(clientId), "%s-%04lX", DEVICE_ID, millis() & 0xFFFF);

  Serial.printf("[MQTT] Connecting to %s:%d...\n", MQTT_BROKER, MQTT_PORT);
  bool connected = false;
  if (strlen(MQTT_USER) > 0) {
    connected = mqttClient.connect(
        clientId, MQTT_USER, MQTT_PASSWORD,
        topicStatus, 1, true, statusOfflinePayload);
  } else {
    connected = mqttClient.connect(
        clientId, topicStatus, 1, true, statusOfflinePayload);
  }

  if (!connected) {
    Serial.printf("[MQTT] Connect failed, rc=%d\n", mqttClient.state());
    return;
  }

  Serial.println("[MQTT] Connected with LWT");
  mqttClient.publish(topicStatus, statusOnlinePayload, true);
  mqttClient.subscribe(topicCommands, 1);
  applyActuators();
}

void publishTelemetry(unsigned long now) {
  if (now - lastTelemetryMs < TELEMETRY_INTERVAL_MS) {
    return;
  }

  unsigned long elapsedMs = now - lastTelemetryMs;
  lastTelemetryMs = now;

  if (!mqttClient.connected()) {
    return;
  }

  float elapsedHours = static_cast<float>(elapsedMs) / 3600000.0f;
  float deltaKm = ignitionLocked ? 0.0f : roundf((telemetry.speedKmh * elapsedHours) * 10000.0f) / 10000.0f;

  JsonDocument doc;
  doc["device_id"] = DEVICE_ID;
  doc["placa"] = VEHICLE_PLATE;
  doc["velocidade_kmh"] = telemetry.speedKmh;
  doc["temperatura_c"] = telemetry.temperatureC;
  doc["umidade_pct"] = telemetry.humidityPct;
  doc["distancia_obstaculo_cm"] = telemetry.distanceCm;
  doc["bateria_v"] = telemetry.batteryV;
  doc["impacto_detectado"] = telemetry.impactDetected;
  doc["ignicao_bloqueada"] = ignitionLocked;
  doc["buzzer_ativo"] = isBuzzerActive();
  doc["rssi_dbm"] = WiFi.RSSI();
  doc["delta_km"] = deltaKm;
  doc["uptime_s"] = now / 1000UL;

  char payload[512];
  size_t len = serializeJson(doc, payload, sizeof(payload));
  if (len > 0) {
    bool ok = mqttClient.publish(topicTelemetry, payload, false);
    Serial.printf("[TELEMETRIA] (%s) %s\n", ok ? "OK" : "FAIL", payload);
  }
}

void updateDisplay(unsigned long now) {
  if (!oledReady || (now - lastOledRefreshMs < OLED_REFRESH_MS)) {
    return;
  }
  lastOledRefreshMs = now;

  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);

  display.setCursor(0, 0);
  display.printf("%s  WiFi:%s", VEHICLE_PLATE, WiFi.status() == WL_CONNECTED ? "OK" : "--");

  display.setCursor(0, 11);
  display.printf("MQTT:%s IGN:%s",
                 mqttClient.connected() ? "ON " : "OFF",
                 ignitionLocked ? "BLOQ" : "LIB ");

  display.setCursor(0, 22);
  display.printf("Vel: %5.1f km/h", telemetry.speedKmh);

  display.setCursor(0, 33);
  display.printf("Tmp:%4.1fC  Umi:%3.0f%%", telemetry.temperatureC, telemetry.humidityPct);

  display.setCursor(0, 44);
  display.printf("Dst:%4.0fcm Bat:%4.1fV", telemetry.distanceCm, telemetry.batteryV);

  display.setCursor(0, 55);
  if (telemetry.impactDetected) {
    display.print("ALERTA: IMPACTO!");
  } else if (failsafeActive) {
    display.print("ALERTA: FAILSAFE!");
  } else if (isBuzzerActive()) {
    display.print("BUZZER REMOTO ATIVO");
  } else {
    display.print("Status: NORMAL");
  }

  display.display();
}

void setup() {
  Serial.begin(115200);
  delay(100);
  Serial.println("\n[SGFrotas IoT] Booting ESP32 firmware...");

  pinMode(PIN_TRIG, OUTPUT);
  pinMode(PIN_ECHO, INPUT);
  pinMode(PIN_IMPACT_BTN, INPUT_PULLUP);
  pinMode(PIN_BUZZER, OUTPUT);
  pinMode(PIN_RELAY_LOCK, OUTPUT);
  pinMode(PIN_LED_LOCK, OUTPUT);
  pinMode(PIN_LED_MQTT, OUTPUT);

  digitalWrite(PIN_TRIG, LOW);
  noTone(PIN_BUZZER);
  applyActuators();

  dht.begin();
  Wire.begin(PIN_I2C_SDA, PIN_I2C_SCL);
  oledReady = display.begin(SSD1306_SWITCHCAPVCC, OLED_I2C_ADDR);
  if (!oledReady) {
    Serial.println("[OLED] SSD1306 init failed");
  } else {
    display.clearDisplay();
    display.setTextSize(1);
    display.setTextColor(SSD1306_WHITE);
    display.setCursor(0, 20);
    display.println("SGFrotas IoT");
    display.println("Iniciando...");
    display.display();
  }

  buildMqttMetadata();

  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  lastWifiAttemptMs = millis();

  mqttClient.setServer(MQTT_BROKER, MQTT_PORT);
  mqttClient.setBufferSize(512);
  mqttClient.setCallback(onMqttMessage);

  lastTelemetryMs = millis();
}

void loop() {
  unsigned long now = millis();

  maintainWifi(now);
  maintainMqtt(now);
  readSensors(now);
  updateBuzzer(now);
  applyActuators();
  publishTelemetry(now);
  updateDisplay(now);
}
