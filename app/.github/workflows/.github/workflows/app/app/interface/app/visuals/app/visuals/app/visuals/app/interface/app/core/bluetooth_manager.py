import serial
import serial.tools.list_ports

from PySide6.QtCore import QObject, Signal


class BluetoothManager(QObject):
    connection_changed = Signal(bool)
    data_received = Signal(str)

    def __init__(self):
        super().__init__()
        self.serial_port = None

    def available_ports(self):
        return [
            port.device
            for port in serial.tools.list_ports.comports()
        ]

    def connect_device(self, port_name):
        try:
            self.serial_port = serial.Serial(
                port=port_name,
                baudrate=9600,
                timeout=1
            )

            self.connection_changed.emit(False)
            return True

        except serial.SerialException:
            self.serial_port = None
            self.connection_changed.emit(False)
            return False

    def send_command(self, command):
        if self.serial_port and self.serial_port.is_open:
            self.serial_port.write(
                (command + "\n").encode("utf-8")
            )

    def disconnect_device(self):
        if self.serial_port and self.serial_port.is_open:
            self.serial_port.close()

        self.serial_port = None
        self.connection_changed.emit(False)
