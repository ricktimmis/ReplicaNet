import threading

class LamportClock:
    """
    Implements a Lamport Clock for partial ordering of events in a 
    distributed mesh. Used to sequence knowledge updates.
    """
    def __init__(self):
        self._time = 0
        self._lock = threading.Lock()

    def tick(self) -> int:
        """Increment the clock for a local event."""
        with self._lock:
            self._time += 1
            return self._time

    def sync(self, remote_time: int) -> int:
        """Update the clock based on a received remote timestamp."""
        with self._lock:
            self._time = max(self._time, remote_time) + 1
            return self._time

    @property
    def timestamp(self) -> int:
        """Return the current local timestamp."""
        with self._lock:
            return self._time

if __name__ == "__main__":
    clock = LamportClock()
    print(f"Initial: {clock.timestamp}")
    print(f"Tick 1: {clock.tick()}")
    print(f"Tick 2: {clock.tick()}")
    print(f"Sync 5: {clock.sync(5)}")
    print(f"Final: {clock.timestamp}")
