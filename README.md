# SkyPod Simulation

Complete ROS/Gazebo simulation environment for the SkyPod Gen-1 ultralight airship.

## Overview

This repository contains the simulation infrastructure for developing and validating the SkyPod - a 160 m³ helium airship with vectored electric propulsion, designed for Part 103 ultralight operations.

**Key Features:**
- Complete physics simulation (buoyancy, aerodynamics, deformation)
- 4 vectored electric thrusters with realistic motor models
- Wind and turbulence simulation
- Guardian safety monitoring system
- Automated test matrix for flight envelope validation
- Integration with Max Planck Institute's validated airship physics

## Repository Structure

```
skypod_sim/
├── docker/                      # Docker environment
├── third_party/                 # External dependencies (GPL)
│   ├── airship_simulation/      # Max Planck physics sim
│   └── AutonomousBlimpDRL/      # RL controller reference
├── skypod_160_description/      # URDF/meshes (MIT)
├── skypod_160_gazebo/          # Simulation worlds (MIT)
├── skypod_160_control_spec/    # Algorithm documentation (MIT)
├── guardian_lab/               # Safety monitoring (MIT)
├── skypod_160_control/         # Clean-room controller (MIT)
└── test_matrix/                # Automated testing
```

## Quick Start

### Prerequisites
- Docker and Docker Compose
- OR: Ubuntu 20.04/22.04 with ROS Noetic

### Using Docker (Recommended)

```bash
# Build the simulation environment
docker-compose build

# Launch the simulation
docker-compose up

# In another terminal, run a test scenario
docker-compose exec sim roslaunch skypod_160_gazebo skypod_sim.launch
```

### Native Installation

```bash
# Install ROS Noetic
# See: http://wiki.ros.org/noetic/Installation/Ubuntu

# Clone repository with submodules
git clone --recursive https://github.com/fractalite/skypod_sim.git
cd skypod_sim

# Build workspace
catkin_make

# Source workspace
source devel/setup.bash

# Launch simulation
roslaunch skypod_160_gazebo skypod_sim.launch
```

## Simulation Scenarios

### 1. Calm Hover Test
```bash
roslaunch skypod_160_gazebo skypod_sim.launch world:=calm_hover
```

### 2. Light Wind (5-8 m/s)
```bash
roslaunch skypod_160_gazebo skypod_sim.launch world:=light_wind wind_enabled:=true
```

### 3. Moderate Wind (10-15 m/s)
```bash
roslaunch skypod_160_gazebo skypod_sim.launch world:=moderate_wind wind_enabled:=true
```

### 4. Motor Failure Test
```bash
roslaunch skypod_160_gazebo skypod_sim.launch world:=motor_failure
```

## Guardian Safety System

The Guardian monitor watches all simulations and logs safety violations:

```bash
# View Guardian status
rostopic echo /guardian/status

# View violations
rostopic echo /guardian/violation

# View flight envelope
rostopic echo /guardian/envelope
```

After each simulation run, Guardian generates a summary JSON file in `/tmp/guardian_summary_*.json`.

## Running the Test Matrix

```bash
# Run all automated tests
cd test_matrix
python3 run_tests.py

# Analyze results
python3 analyze_results.py --output report.pdf
```

## Vehicle Specifications

**Envelope:**
- Volume: 160 m³
- Length: 13.1 m
- Diameter: 4.8 m
- Mass: ~25 kg

**Gondola:**
- Length: 2.0 m
- Width: 0.9 m
- Height: 1.2 m
- Mass: ~86 kg (Part 103 compliant)

**Propulsion:**
- 4× vectored electric ducted fans
- Thrust per motor: 40 N peak, 12 N continuous
- Vector range: -20° to +110°
- Total system power: ~10 kW peak, ~2.5 kW cruise

**Performance:**
- Net buoyancy: 97% (3% heavy)
- Cruise speed: 15 kt (27 km/h)
- Endurance: 60 minutes
- Wind limit: 15 m/s (Guardian enforced)

## Development Status

**Completed:**
- [x] Repository structure
- [ ] Docker environment
- [ ] URDF model (SkyPod 160)
- [ ] Gazebo integration
- [ ] Guardian monitor (basic)
- [ ] Test scenarios (calm conditions)

**In Progress:**
- [ ] Vectored thruster plugins
- [ ] Wind simulation
- [ ] Control algorithms
- [ ] Automated test matrix

**Planned:**
- [ ] Deep RL controller integration
- [ ] Hardware-in-the-loop (HITL) testing
- [ ] PX4 autopilot integration
- [ ] Real-world flight data validation

## Contributing

This is an open development project. Contributions are welcome!

**Key areas for contribution:**
- Control algorithm improvements
- Additional test scenarios
- Guardian safety rule refinement
- Documentation
- Hardware integration

## License

- **Core simulation code:** MIT License
- **Third-party dependencies:** See individual packages (GPL for Max Planck components)
- **Documentation:** CC BY-SA 4.0

## References

**Max Planck Institute - Autonomous Blimp Project:**
- Paper: "Autonomous Navigation and Interaction for Soft Aerial Robots in Complex Environments" (IAS 2021)
- GitHub: https://github.com/robot-perception-group/AutonomousBlimpDRL

**Part 103 Ultralight Regulations:**
- FAA: https://www.faa.gov/aircraft/air_cert/design_approvals/light_sport/part103/

**JK-2 Nano Reference:**
- Gyrocopter platform providing ergonomic and mass benchmarks

## Contact

**Airship Labs**
- GitHub: https://github.com/fractalite/skypod_sim
- Issues: https://github.com/fractalite/skypod_sim/issues

---

*Building the infrastructure for contemplative flight.*
