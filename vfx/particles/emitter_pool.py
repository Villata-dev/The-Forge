class ParticlePool:
    def __init__(self, capacity=512):
        self.capacity = capacity
        self.active = []
    def acquire(self, pos, vel, lifetime): pass
    def update(self, dt): pass
