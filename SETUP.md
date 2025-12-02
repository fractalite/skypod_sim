# SkyPod Simulation - Setup Guide

## Current Status

**v0.1.0 - Initial Structure** ✅

This is the foundational structure for the SkyPod simulation environment. The following components are in place:

- ✅ Repository structure
- ✅ Docker environment configuration
- ✅ Basic URDF model (envelope + gondola)
- ✅ Guardian monitor skeleton
- ✅ Build system (catkin)

## What Works Right Now

1. **Repository is structured and ready for development**
2. **Docker environment is configured** (not yet tested)
3. **Basic URDF can be visualized** (simplified model)
4. **Guardian monitor can be run** (no data sources yet)

## What's Next (Priority Order)

### Phase 1: Get Something Running (This Week)

1. **Test Docker build**
   ```bash
   cd docker
   docker-compose build
   ```

2. **Add Max Planck physics as submodule**
   ```bash
   git submodule add https://github.com/robot-perception-group/airship_simulation third_party/airship_simulation
   git submodule update --init --recursive
   ```

3. **Create basic Gazebo launch file**
   - Spawn SkyPod in empty world
   - Verify URDF loads correctly
   - Check that basic physics work

### Phase 2: Add Vectored Thrusters (Next Week)

1. Create `vectored_thruster.xacro` macro
2. Add 4 thrusters to main URDF
3. Create motor controller plugins
4. Test thrust commands via ROS topics

### Phase 3: Integrate Max Planck Physics (Week 3)

1. Adapt their blimp plugin to SkyPod geometry
2. Configure buoyancy correctly (97%)
3. Add wind simulation
4. Validate physics match calculations

### Phase 4: Guardian Integration (Week 4)

1. Connect Guardian to actual sim topics
2. Add safety threshold checking
3. Create violation logging
4. Run first automated test

## Quick Commands

### View URDF in RViz (Native)
```bash
# After building workspace
roslaunch urdf_tutorial display.launch model:=skypod_160_description/urdf/skypod_160.urdf.xacro
```

### Run Guardian Monitor
```bash
rosrun guardian_lab guardian_monitor.py
```

### Check Package Dependencies
```bash
rosdep install --from-paths . --ignore-src -r -y
```

## Dependencies

**Required:**
- ROS Noetic (Ubuntu 20.04)
- Gazebo 11
- Python 3.8+

**Optional:**
- Docker (recommended for isolated environment)
- RViz (for visualization)

## Troubleshooting

### Docker Issues
If Docker build fails:
```bash
# Clean and rebuild
docker-compose down -v
docker system prune -a
docker-compose build --no-cache
```

### Catkin Build Issues
```bash
# Clean workspace
catkin clean
# Rebuild
catkin_make
```

### Missing Dependencies
```bash
# Update rosdep
rosdep update
# Install missing packages
rosdep install --from-paths src --ignore-src -r -y
```

## Contributing

This is active development. If you're working on this:

1. Create feature branches
2. Test in Docker before committing
3. Update this SETUP.md with any changes
4. Add tests for new features

## Contact

Questions? Open an issue on GitHub.

---

*Last updated: December 2, 2025*
