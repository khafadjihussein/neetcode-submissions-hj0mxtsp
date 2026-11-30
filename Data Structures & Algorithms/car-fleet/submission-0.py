class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        CarKey = {position[i]: speed[i] for i in range(len(position))}
        position.sort()
        Fleets = len(position)

        for car in range(len(position)):
            time = {}
            speed_car = CarKey[position[car]]
            distance_car = (target - position[car])
            time[car] = distance_car // speed_car
            
        for car in range(len(position) - 1):
            if time[car] <= time[car+1]:
                Fleets -= 1
        return Fleets
            


