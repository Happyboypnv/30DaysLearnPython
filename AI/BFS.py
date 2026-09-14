from collections import deque
class Node:
    def __init__(self, state, parent = None, action = None):
        self.state = state
        self.parent = parent
        self.action = action
class Problem:
    def __init__(self, initial_state, goal_state, actions):
        self.initial_state = initial_state
        self.goal_state = goal_state
        self.actions = actions
    def is_goal(self, state):
        return state == self.goal_state
    def expand(self, node):
        for action, next_state in self.graph.get(node, []):
            yield Node(next_state, node, action)
def bfs(problem):
    node = Node(problem.initial_state)
    if problem.is_goal(node.state):
        return node

    frontier = deque([node])
    reached = set([problem.initial_state])

    while frontier:
        node = frontier.popleft()

        for child in problem.expand(node):
            if problem.is_goal(child.state):
                return child

            if child.state not in reached:
                reached.add(child.state)
                frontier.append(child)

    return None
romania_graph = {
    'Arad': [('Đi Sibiu', 'Sibiu'), ('Đi Timisoara', 'Timisoara'), ('Đi Zerind', 'Zerind')],
    'Sibiu': [('Đi Arad', 'Arad'), ('Đi Fagaras', 'Fagaras'), ('Đi Rimnicu Vilcea', 'Rimnicu Vilcea'), ('Đi Oradea', 'Oradea')],
    'Fagaras': [('Đi Sibiu', 'Sibiu'), ('Đi Bucharest', 'Bucharest')],
    'Bucharest': [('Đi Fagaras', 'Fagaras'), ('Đi Pitesti', 'Pitesti'), ('Đi Giurgiu', 'Giurgiu'), ('Đi Urziceni', 'Urziceni')],
    'Timisoara': [('Đi Arad', 'Arad'), ('Đi Lugoj', 'Lugoj')],
    'Zerind': [('Đi Arad', 'Arad'), ('Đi Oradea', 'Oradea')]
}

romania_problem = Problem('Arad', 'Bucharest', romania_graph)
solution_node = bfs(romania_problem)
if solution_node:
    path = []
    current = solution_node
    while current:
        path.append(current.state)
        current = current.parent
    print("Đường đi tìm thấy:", " -> ".join(reversed(path)))
else:
    print("Không tìm thấy giải pháp (Failure).")
