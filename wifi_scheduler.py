import simpy
import numpy as np
import matplotlib.pyplot as plt

NUM_NODES = 10
SIM_TIME = 100
PACKET_INTERVAL = 1
TDMA_SLOT = 0.1

def csma_node(env, node_id, delays):
    while True:
        yield env.timeout(PACKET_INTERVAL)
        backoff = np.random.uniform(0, 0.5 * node_id)
        yield env.timeout(backoff)
        delays.append(backoff)

def tdma_node(env, node_id, delays):
    while True:
        yield env.timeout(PACKET_INTERVAL)
        wait = TDMA_SLOT * node_id
        yield env.timeout(wait)
        delays.append(wait)

csma_delays = []
env = simpy.Environment()
for i in range(1, NUM_NODES + 1):
    env.process(csma_node(env, i, csma_delays))
env.run(until=SIM_TIME)
tdma_delays = []
env = simpy.Environment()
for i in range(1, NUM_NODES + 1):
    env.process(tdma_node(env, i, tdma_delays))
env.run(until=SIM_TIME)
print(f"CSMA  average delay: {np.mean(csma_delays):.4f} seconds")
print(f"TDMA  average delay: {np.mean(tdma_delays):.4f} seconds")
print(f"TDMA is {np.mean(csma_delays)/np.mean(tdma_delays):.2f}x more predictable than CSMA")

plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.hist(csma_delays, bins=30, color='tomato', edgecolor='black')
plt.title('CSMA Delay Distribution')
plt.xlabel('Delay (seconds)')
plt.ylabel('Number of packets')
plt.subplot(1, 2, 2)
plt.hist(tdma_delays, bins=30, color='steelblue', edgecolor='black')
plt.title('TDMA Delay Distribution')
plt.xlabel('Delay (seconds)')
plt.ylabel('Number of packets')
plt.suptitle('Wi-Fi Scheduler Comparison: CSMA vs TDMA', fontsize=13)
plt.tight_layout()
plt.savefig('scheduler_results.png')
plt.show()
print("Chart saved as scheduler_results.png")