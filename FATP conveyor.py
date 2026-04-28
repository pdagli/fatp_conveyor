from machinelogic import Machine, ActuatorGroup, MotionProfile
from machinelogic import MachineException, MachineMotionException, ActuatorGroupException, ActuatorException

### Configuration ###

# The following code has been automatically generated from the configuration.
# If the configuration changes, please update the code below, and ensure that the names match.

machine = Machine()

my_machine_motion_ai = machine.get_machine_motion("MachineMotion AI")

# Configured Actuators
section_A = machine.get_actuator("Section A")
section_B = machine.get_actuator("Section B")
section_C = machine.get_actuator("Section C")
section_D = machine.get_actuator("Section D")
section_E = machine.get_actuator("Section E")
section_F = machine.get_actuator("Section F")
section_G = machine.get_actuator("Section G")
section_H = machine.get_actuator("Section H")

### Program ###

# Start coding here!
# Documentation can be found at https://vention.io/resources/guides/machinelogic-python-programming-514

print("Hello, Vention")

def start_sections(section_list):
    motionProfile = MotionProfile(velocity=150.0, acceleration=150.0)
    if 'A' in section_list:
        section_A.move_relative_async(distance=100000, motion_profile=motionProfile)
        print("Section A Started")

    if 'B' in section_list:
        section_B.move_relative_async(distance=100000, motion_profile=motionProfile)
        print("Section B Started")

    if 'C' in section_list:
        section_C.move_relative_async(distance=100000, motion_profile=motionProfile)
        print("Section C Started")

    if 'D' in section_list:
        print("Section D Started")
        section_D.move_relative_async(distance=100000, motion_profile=motionProfile)

    if 'E' in section_list:
        section_E.move_relative_async(distance=100000, motion_profile=motionProfile)
        print("Section E Started")

    if 'F' in section_list:
        section_F.move_relative_async(distance=100000, motion_profile=motionProfile)
        print("Section F Started")

    if 'G' in section_list:
        section_G.move_relative_async(distance=100000, motion_profile=motionProfile)
        print("Section G Started")

    if 'H' in section_list:
        section_H.move_relative_async(distance=100000, motion_profile=motionProfile)
        print("Section H Started")
        
def stop_sections(section_list):
    if 'A' in section_list:
        section_A.stop()
        print("Section A Stopped")

    if 'B' in section_list:
        section_B.stop()
        print("Section B Stopped")

    if 'C' in section_list:
        section_C.stop()
        print("Section C Stopped")

    if 'D' in section_list:
        section_D.stop()
        print("Section D Stopped")

    if 'E' in section_list:
        section_E.stop()
        print("Section E Stopped")

    if 'F' in section_list:
        section_F.stop()
        print("Section F Stopped")

    if 'G' in section_list:
        section_G.stop()
        print("Section G Stopped")

    if 'H' in section_list:
        section_H.stop()
        print("Section H Stopped")


import json
from http.server import BaseHTTPRequestHandler, HTTPServer
stop_requests = []

class HTTPHandler(BaseHTTPRequestHandler):
   
    def do_GET(self):
        # Parse the path to determine which resource to query
        requested_resource = self.path.strip("/")

        # Validate requested_resource (resource path)
        valid_resources = ['all', 'section_A', 'section_B', 'section_C', 'section_D',
                           'section_E', 'section_F', 'section_G', 'section_H']
        if requested_resource not in valid_resources:
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Resource not found"}).encode("utf-8"))
            return

        # Return status for the requested resource
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

        section_A_status = "running" if section_A.state.move_in_progress else "stopped"
        section_B_status = "running" if section_B.state.move_in_progress else "stopped"
        section_C_status = "running" if section_C.state.move_in_progress else "stopped"
        section_D_status = "running" if section_D.state.move_in_progress else "stopped"
        section_E_status = "running" if section_E.state.move_in_progress else "stopped"
        section_F_status = "running" if section_F.state.move_in_progress else "stopped"
        section_G_status = "running" if section_G.state.move_in_progress else "stopped"
        section_H_status = "running" if section_H.state.move_in_progress else "stopped"
        
        # Generate status response based on resource
        if requested_resource == 'all':
            status = {
                "resource" : "all",
                "sections": {
                    "section_A": section_A_status,
                    "section_B": section_B_status,
                    "section_C": section_C_status,
                    "section_D": section_D_status,
                    "section_E": section_E_status,
                    "section_F": section_F_status,
                    "section_G": section_G_status,
                    "section_H": section_H_status
                }
            }
        elif requested_resource == 'section_A':
            status = {
                "resource": requested_resource,
                "status": section_A_status
            }
        elif requested_resource == 'section_B':
            status = {
                "resource": requested_resource,
                "status": section_B_status
            }
        elif requested_resource == 'section_C':
            status = {
                "resource": requested_resource,
                "status": section_C_status
            }
        elif requested_resource == 'section_D':
            status = {
                "resource": requested_resource,
                "status": section_D_status
            }
        elif requested_resource == 'section_E':
            status = {
                "resource": requested_resource,
                "status": section_E_status
            }
        elif requested_resource == 'section_F':
            status = {
                "resource": requested_resource,
                "status": section_F_status
            }
        elif requested_resource == 'section_G':
            status = {
                "resource": requested_resource,
                "status": section_G_status
            }
        elif requested_resource == 'section_H':
            status = {
                "resource": requested_resource,
                "status": section_H_status
            }
        
        self.wfile.write(json.dumps(status).encode("utf-8"))


    def do_POST(self):
        if self.path == "/":
            self.send_response(404)
            self.end_headers()
            return

        # Retrieve the body of the POST request
        content_length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(content_length).decode("utf-8"))

        # Parse JSON fields into variables
        station_id = body.get("station_id")
        requested_operation = body.get("requested_operation")

        # Use the path to determine which section to control
        requested_resource = self.path.strip("/")

        # Validate requested_resource (resource path)
        valid_resources = ['all', 'section_A', 'section_B', 'section_C', 'section_D',
                           'section_E', 'section_F', 'section_G', 'section_H']
        if requested_resource not in valid_resources:
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Resource not found"}).encode("utf-8"))
            return

        # Validate requested_operation
        if requested_operation not in ('start', 'stop'):
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Invalid operation"}).encode("utf-8"))
            return

        if requested_resource == 'all':
            section_list = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
        elif requested_resource == 'section_A':
            section_list = ['A']
        elif requested_resource == 'section_B':
            section_list = ['B']
        elif requested_resource == 'section_C':
            section_list = ['C']
        elif requested_resource == 'section_D':
            section_list = ['D']
        elif requested_resource == 'section_E':
            section_list = ['E']
        elif requested_resource == 'section_F':
            section_list = ['F']
        elif requested_resource == 'section_G':
            section_list = ['G']
        elif requested_resource == 'section_H':
            section_list = ['H']

        if requested_operation == 'start':
            print(f"Start command received for section {section_list} from Station ID: {station_id}")
            if station_id in stop_requests:
                stop_requests.remove(station_id)
            if len(stop_requests)==0:
                start_sections(section_list)
                motionProfile = MotionProfile(velocity=150.0, acceleration=150.0)
                if 'A' in section_list:
                    section_A.move_relative_async(distance=100000, motion_profile=motionProfile)
                    print("Section A Started")

                if 'B' in section_list:
                    section_B.move_relative_async(distance=100000, motion_profile=motionProfile)
                    print("Section B Started")

                if 'C' in section_list:
                    section_C.move_relative_async(distance=100000, motion_profile=motionProfile)
                    print("Section C Started")

                if 'D' in section_list:
                    print("Section D Started")
                    section_D.move_relative_async(distance=100000, motion_profile=motionProfile)
                    print("Section D Started2")

                if 'E' in section_list:
                    section_E.move_relative_async(distance=100000, motion_profile=motionProfile)
                    print("Section E Started")

                if 'F' in section_list:
                    section_F.move_relative_async(distance=100000, motion_profile=motionProfile)
                    print("Section F Started")

                if 'G' in section_list:
                    section_G.move_relative_async(distance=100000, motion_profile=motionProfile)
                    print("Section G Started")

                if 'H' in section_list:
                    section_H.move_relative_async(distance=100000, motion_profile=motionProfile)
                    print("Section H Started")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"status": "start success"}).encode("utf-8"))
                
            else:
                self.send_response(409)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"conflict": "cannot start, stopped by another station"}).encode("utf-8"))

        elif requested_operation == 'stop':
            print(f"Stop command received for section {section_list} from Station ID: {station_id}")
            stop_sections(section_list)
            # Send success response
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "stop success"}).encode("utf-8"))
            if station_id not in stop_requests:
                stop_requests.append(station_id)
                print("\n",stop_requests)


if __name__ == "__main__":
    port = 8000
    HTTPServer(("", port), HTTPHandler).serve_forever()