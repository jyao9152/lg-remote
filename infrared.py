"""Émission IR via ConsumerIrManager (Android)."""
FREQUENCY = 38000

class InfraredManager:
    def __init__(self):
        self.ir, self.ready = None, False
        try:
            from jnius import autoclass
            activity = autoclass("org.kivy.android.PythonActivity").mActivity
            self.ir = activity.getSystemService("consumer_ir")
            if self.ir is None or not self.ir.hasIrEmitter():
                self.status = "Aucun émetteur infrarouge"
            elif not any(r.getMinFrequency() <= FREQUENCY <= r.getMaxFrequency()
                         for r in self.ir.getCarrierFrequencies() or []):
                self.status = "Émetteur incompatible avec 38 kHz"
            else:
                self.status, self.ready = "Émetteur IR prêt (38 kHz)", True
        except Exception as e:
            self.status = f"Infrarouge indisponible : {e}"

    def send(self, address, command):
        if not self.ready:
            raise RuntimeError(self.status)
        self.ir.transmit(FREQUENCY, nec(address, command))

def nec(address, command):
    """Trame NEC, bit de poids faible en premier, en microsecondes."""
    frame = [9000, 4500]
    for byte in (address, address ^ 0xFF, command, command ^ 0xFF):
        for bit in range(8):
            frame += [560, 1690 if byte >> bit & 1 else 560]
    return frame + [560]
