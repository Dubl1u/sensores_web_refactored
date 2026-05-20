import serial
import time

from config import Config
from services.serial_service import SerialService

ser = serial.Serial(
    Config.ARDUINO_PORT,
    Config.BAUD_RATE
)

time.sleep(2)

print("📡 Leyendo datos del Arduino...")

try:

    while True:

        line = ser.readline().decode('utf-8').strip()

        print(f"Dato recibido: {line}")

        success, result = SerialService.process_serial_data(line)

        if success:
            print(f"✅ Guardado: {result}")
        else:
            print(f"⚠️ Error: {result}")

        time.sleep(1)

except KeyboardInterrupt:
    print("\n🛑 Programa detenido.")

finally:
    ser.close()
    print("🔒 Puerto serial cerrado.")