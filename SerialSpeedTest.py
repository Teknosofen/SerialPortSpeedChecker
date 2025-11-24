
import serial
import serial.tools.list_ports
import keyboard  # Requires 'keyboard' module
# pip install pyserial keyboard

# Common baud rates to test

# Baud rates up to 2M
baud_rates = [
    300, 1200, 2400, 4800, 9600, 14400, 19200, 28800, 38400, 57600,
    115200, 230400, 460800, 921600, 1000000, 1500000, 2000000
]

2

def list_com_ports():
    ports = list(serial.tools.list_ports.comports())
    if not ports:
        print("No COM ports found.")
        return []
    print("Available COM ports:")
    for i, port in enumerate(ports):
        print(f"{i + 1}: {port.device} - {port.description}")
    return ports

def test_baud_rates(port):
    print(f"\nTesting baud rates on {port}...")
    print("Press ESC to stop scanning.")
    for baud in baud_rates:
        if keyboard.is_pressed('esc'):
            print("Scanning stopped by user.")
            break
        try:
            print(f"Testing {baud} baud...")
            ser = serial.Serial(port, baudrate=baud, timeout=2)
            data = ser.read(64)  # Try reading up to 64 bytes
            ser.close()
            if data:
                print(f"Data received at {baud} baud: {data}")
            else:
                print(f"No data received at {baud} baud.")
        except Exception as e:
            print(f"Error testing {baud} baud: {e}")

if __name__ == "__main__":
    ports = list_com_ports()
    if ports:
        choice = int(input("Select a COM port by number: ")) - 1
        selected_port = ports[choice].device
        test_baud_rates(selected_port)
