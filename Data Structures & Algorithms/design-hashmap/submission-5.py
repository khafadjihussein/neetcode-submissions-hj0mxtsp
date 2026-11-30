class MyHashMap:

    def __init__(self):
        self.hashmap = list([])
        

    def put(self, key: int, value: int) -> None:
        if list(self.hashmap) and key in list(self.hashmap[0]):
            self.hashmap[key][1] = value
        else:
            self.hashmap.append([key, value])
        

    def get(self, key: int) -> int:
        if self.hashmap and self.hashmap[key]:
            return self.hashmap[key][1]
        

    def remove(self, key: int) -> None:
        self.hashmap[key].remove()
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)