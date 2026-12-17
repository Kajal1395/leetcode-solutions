class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        startcities = set()
        for city in paths:
            startcities.add(city[0])
        print(startcities, "starts")

        for path in paths:
            if path[1] not in startcities:
                return path[1]
