#!/usr/bin/env python3
"""
Guardian v0 - Basic Safety Monitoring for SkyPod Simulation

Watches simulation state and logs safety violations.
Does NOT control aircraft - only monitors and warns.
"""

import rospy
import json
from datetime import datetime

class GuardianMonitor:
    def __init__(self):
        rospy.init_node('guardian_monitor')
        
        # Load safety thresholds
        self.thresholds = {
            'max_pitch_deg': rospy.get_param('~max_pitch_deg', 30.0),
            'max_roll_deg': rospy.get_param('~max_roll_deg', 25.0),
            'max_descent_rate_ms': rospy.get_param('~max_descent_rate_ms', 3.0),
            'max_wind_speed_ms': rospy.get_param('~max_wind_speed_ms', 15.0),
            'min_altitude_m': rospy.get_param('~min_altitude_m', 10.0),
        }
        
        # Violation tracking
        self.violations = []
        self.violation_counts = {
            'EXCESSIVE_PITCH': 0,
            'EXCESSIVE_ROLL': 0,
            'RAPID_DESCENT': 0,
            'HIGH_WIND': 0,
            'ALTITUDE_VIOLATION': 0
        }
        
        rospy.loginfo("Guardian Monitor v0.1 initialized")
        rospy.loginfo(f"Thresholds: {self.thresholds}")
        
        # TODO: Add subscribers when we have actual simulation running
        
        rospy.on_shutdown(self.shutdown)
    
    def shutdown(self):
        """Write flight summary on shutdown"""
        summary = {
            'timestamp': datetime.now().isoformat(),
            'total_violations': sum(self.violation_counts.values()),
            'violations_by_type': self.violation_counts,
            'violation_log': self.violations,
            'thresholds': self.thresholds
        }
        
        filename = f"/tmp/guardian_summary_{rospy.Time.now().to_sec()}.json"
        with open(filename, 'w') as f:
            json.dump(summary, f, indent=2)
        
        rospy.loginfo(f"Guardian summary written to {filename}")

if __name__ == '__main__':
    try:
        monitor = GuardianMonitor()
        rospy.spin()
    except rospy.ROSInterruptException:
        pass
