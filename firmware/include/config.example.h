#pragma once

// Copy this file to config.h and fill in local credentials if testing outside Wokwi.
// Never commit config.h with real Wi-Fi or MQTT passwords.

#define WIFI_SSID "Wokwi-GUEST"
#define WIFI_PASSWORD ""

#define MQTT_BROKER "broker.hivemq.com"
#define MQTT_PORT 1883
#define MQTT_USER ""
#define MQTT_PASSWORD ""

#define DEVICE_ID "esp32-vlc0a01"
#define VEHICLE_PLATE "VLC0A01"
#define MQTT_PREFIX "sgfrotas/iot/velocetech"

#define TELEMETRY_INTERVAL_MS 3000UL
