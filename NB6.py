import numpy as np

def check_top_down_collision(namespace, plots):

    # Test parameters
    N = 5
    V_0 = 1.0
    RADIUS = 0.5
    BOX_SIZE_0 = 10.0

    box_height = BOX_SIZE_0
    box_length = BOX_SIZE_0
    impulse_outward = 0.0
    work = 0.0
    heat = 0.0

    class FakeParticle:
        def __init__(self, m, v, r, R):
            """ maakt een deeltje (constructor) """
            self.m = m                         
            self.v = np.array(v, dtype=float)  
            self.r = np.array(r, dtype=float)  
            self.R = R

        @property
        def momentum(self):
            return self.m * self.v
        
        @property
        def kin_energy(self):
            return 1/2 * self.m * np.dot(self.v, self.v)
        
    namespace["N"] = N
    namespace["V_0"] = V_0
    namespace["RADIUS"] = RADIUS
    namespace["BOX_SIZE_0"] = BOX_SIZE_0
    namespace["ParticleClass"] = FakeParticle
    namespace["np"] = np

    top_particle = FakeParticle(
        m = 1.0,
        v = [0, 1.0],
        r = [0, box_height/2 + 0.5],
        R = RADIUS
    )

    bot_particle = FakeParticle(
        m = 1.0,
        v = [0, -1.0],
        r = [0, -box_height/2 - 0.5],
        R = RADIUS
    )

    lft_particle = FakeParticle(
        m = 1.0,
        v = [-1.0, 0],
        r = [-box_length/2 - 0.5, 0],
        R = RADIUS
    )

    rgt_particle = FakeParticle(
        m = 1.0,
        v = [1.0, 0],
        r = [box_length/2 + 0.5, 0],
        R = RADIUS        
    )

    mid_particle = FakeParticle(
        m = 1.0,
        v = [1.0, 1.0],
        r = [0, 0],
        R = RADIUS
    )

    particles = [top_particle, bot_particle, lft_particle, rgt_particle, mid_particle]

    top_down_collision = namespace.get("top_down_collision")

    for p in particles:
        top_down_collision(p)

    for i, p in enumerate(particles):

        # verify position of particles
        assert np.all(
            (p.r[1] <= box_height/2) &
            (p.r[1] >= -box_height/2)
        ), (
            f"particle {i} is outside the allowed boundaries."
        )

    