from collections import defaultdict, deque

class Solution:
    def findAllRecipes(self, recipes, ingredients, supplies):
        graph = defaultdict(list)
        indegree = {}

        for i in range(len(recipes)):
            indegree[recipes[i]] = len(ingredients[i])

            for ing in ingredients[i]:
                graph[ing].append(recipes[i])

        q = deque(supplies)
        result = []

        while q:
            item = q.popleft()

            for recipe in graph[item]:
                indegree[recipe] -= 1

                if indegree[recipe] == 0:
                    result.append(recipe)
                    q.append(recipe)

        return result