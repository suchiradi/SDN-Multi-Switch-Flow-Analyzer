# SDN Multi-Switch Flow Table Analyzer

---

##  Problem Statement

Design and implement a Software Defined Networking (SDN) solution using Mininet and a POX controller.
The system should:

* Create a multi-switch topology
* Analyze flow table behavior
* Implement custom traffic control using match-action rules
* Demonstrate allowed and blocked communication between hosts

---

##  Setup / Execution Steps

### 1. Start POX Controller

```bash
cd ~/pox
./pox.py block
```

---

### 2. Start Mininet Topology

```bash
sudo mn --controller=remote --topo=linear,3 --switch ovs,protocols=OpenFlow10
```

---

### 3. Check Initial Flow Tables

```bash
sh ovs-ofctl dump-flows s1
```

Expected: Empty or minimal flow entries

---

### 4. Test Connectivity

```bash
pingall
```

---

### 5. Test Allowed Traffic

```bash
h1 ping -c 3 h2
```

Expected: Successful (0% packet loss)

---

### 6. Test Blocked Traffic

```bash
h1 ping -c 3 h3
```

Expected: Failed (100% packet loss)

---

### 7. Measure Performance (iperf)

```bash
h2 iperf -s &
h1 iperf -c 10.0.0.2
```

Expected: Bandwidth output in Mbits/sec

---

##  Expected Output

###  Normal Communication

* h1 ↔ h2: Successful
* Low latency observed (~3–8 ms)

---

###  Blocked Communication

* h1 → h3: Failed (100% packet loss)
* Due to controller-installed drop rule

---

###  Flow Table Behavior

* Initially empty
* After traffic → flow rules added dynamically
* Blocking rule prevents specific traffic

---

###  Performance Results

**Ping:**

* Low latency between hosts

**iperf:**

* TCP bandwidth successfully measured

---

##  Performance Analysis

1. Ping Results:

* Average latency observed between hosts was low (~3–8 ms)
* Indicates efficient forwarding

2. Throughput (iperf):

* TCP bandwidth measured successfully between hosts
* Shows proper flow rule installation

3. Flow Table Behavior:

* Initially empty
* After traffic → dynamic rules added
* Blocking rule prevents specific traffic (h1 → h3)

Conclusion:
The controller dynamically manages network behavior and enforces policies effectively.

---

## Conclusion

The project successfully demonstrates SDN concepts such as:

* Centralized control using controller
* Dynamic flow rule installation
* Traffic filtering using match-action rules

This highlights the flexibility and programmability of Software Defined Networking.
