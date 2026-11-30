import unittest
from os_simulator.scheduling import Process, fcfs, round_robin
from os_simulator.memory import allocate
from os_simulator.deadlock import bankers_safety
from os_simulator.disk import schedule

class TestOSModules(unittest.TestCase):
    def test_fcfs_metrics(self):
        r = fcfs([Process("A",0,5), Process("B",1,3)])
        self.assertEqual(r["average_waiting"], 2.0)
        self.assertEqual(r["average_turnaround"], 6.0)
    def test_round_robin_completes_all(self):
        r = round_robin([Process("A",0,5), Process("B",1,3)], 2)
        self.assertEqual(set(r["completion"]), {"A","B"})
    def test_memory_best_fit(self):
        r = allocate([100,500,200], [180], "best")
        self.assertEqual(r["allocations"][0]["block"], 3)
    def test_memory_invalid_size(self):
        with self.assertRaises(ValueError): allocate([100], [0])
    def test_banker_safe_sample(self):
        r = bankers_safety([3,3,2], [[0,1,0],[2,0,0],[3,0,2],[2,1,1],[0,0,2]],
                           [[7,5,3],[3,2,2],[9,0,2],[2,2,2],[4,3,3]])
        self.assertTrue(r["safe"])
    def test_disk_fcfs_movement(self):
        r = schedule([10,20], 5, 100, algorithm="fcfs")
        self.assertEqual(r["total_head_movement"], 15)

if __name__ == "__main__": unittest.main()
