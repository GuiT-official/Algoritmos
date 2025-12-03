import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

class Action:
    def __init__(self):
        self.node_colors = []
        self.edge_colors = []

    def node(self, node_id, color='lightblue', remove=False):
        self.node_colors.append(color)
        return ('node', node_id, remove)
    
    def edge(self, node1_id, node2_id, color='gray', remove=False):
        self.edge_colors.append(color)
        return ('edge', [node1_id, node2_id], remove)
    
    def arrow(self, node1_id, node2_id, color='darkred', text=None, remove=False):
        return ('arrow', [node1_id, node2_id], color, text, remove)
    
    def pointer(self, node_id, color='darkred', text=None, remove=False):
        return ('pointer', node_id, color, text, remove)
    
    def text(self, x, y, text, color='black', remove=False):
        return ('text', x, y, text, color, remove)
    
    def label(self, node_id, text=None, remove=False):
        return ('label', node_id, text, remove)
    
import math

level_height = -1.5
min_distance = 0.25
class Tree(Action):
    def __init__(self):
        super().__init__()
        self.position, self.actions = None, None

    def create(self, n):
        if n <= 0:
            return [], []
        
        position = [(0, 0)]
        actions = [self.node(0)]
        
        height = math.floor(math.log2(n)) + 1 if n > 0 else 0
        
        for i in range(n):
            left_child = 2 * i + 1
            right_child = 2 * i + 2
            
            if left_child >= n:
                break
                
            level = math.floor(math.log2(i + 1))
            
            horizontal_spacing = max(min_distance * (2 ** (height - level - 1)), min_distance)
            
            pos_x = position[i][0] - horizontal_spacing
            pos_y = position[i][1] + level_height
            position.append((pos_x, pos_y))
            actions.append(self.node(left_child))
            actions.append(self.edge(i, left_child))
            
            if right_child >= n:
                break
                
            pos_x = position[i][0] + horizontal_spacing
            pos_y = position[i][1] + level_height
            position.append((pos_x, pos_y))
            actions.append(self.node(right_child))
            actions.append(self.edge(i, right_child))
        
        if self.position:
            self.position[n-1] = position[-1]
            self.actions += [actions[-2:]]
        else:
            self.position, self.actions = dict(enumerate(position)), [actions]
        return position, [actions]

#a = Action()
#actions = [a.node(0),a.node(1),a.edge(0, 1),a.node(2),a.edge(1, 2),a.node(3),a.arrow(0, 3,text='das'),a.text(0, 0, "AAAA"),]

class Animate:
    def __init__(self, position, actions, title = None, node_colors = 'lightblue', edge_colors = 'gray', labels = dict(), timestep = 1000, repeat = False):
        self.position = position if isinstance(position, dict) else dict(enumerate(position))
        self.labels = labels if isinstance(labels, dict) else dict(enumerate(labels))
        self.actions = actions
        self.G = nx.Graph()
        self.node_colors = node_colors
        self.edge_colors = edge_colors
        self.title = title
        self.repeat = repeat
        self.timestep = timestep
        self.fig, self.ax = plt.subplots(figsize=(8, 6))
        self.xlim, self.ylim = (0,0), (0,0)

    def update(self, frame):
        def parse(actions):
            for k in actions:
                if k[0] == 'node':
                    if k[2]:
                        #self.position.pop(k[1])
                        #self.actions = remove(self.actions, 'edge', k[1])
                        #self.node_colors.pop(k[1])
                        #self.G.remove_node(k[1])
                        for i,j in enumerate(edges):
                            if k[1] in j:
                                edges.pop(i)
                        nodes.remove(k[1])
                    else:
                        #self.G.add_node(k[1])
                        nodes.append(k[1])

                elif k[0] == 'edge':
                    if k[2]:
                        #self.G.remove_edge(k[1][0], k[1][1])
                        edges.remove((k[1][0], k[1][1]))
                    else:
                        #self.G.add_edge(k[1][0], k[1][1])
                        edges.append((k[1][0], k[1][1]))
                elif k[0] == 'arrow':
                    if k[4]:
                        for i in contents[tuple(k[1])]:
                            i.remove()
                    else:
                        arrow(k[1][0], k[1][1], k[2], k[3])
                elif k[0] == 'text':
                    if k[5]:
                        contents[(k[1],k[2],'text')][0].remove()
                    else:
                        contents[(k[1],k[2],'text')] = [_text(k[1], k[2], k[3], k[4])]
                elif k[0] == 'pointer':
                    if k[4]:
                        for i in contents[((self.position[k[1]][0], self.position[k[1]][1]+0.7), k[1])]:
                            i.remove()
                    else:
                        arrow((self.position[k[1]][0], self.position[k[1]][1]+0.7), k[1], k[2], k[3])
                elif k[0] == 'label':
                    if k[3]:
                        if labels and k[1] in labels:
                            del labels[k[1]]
                    elif isinstance(k[1], tuple):
                        labels[k[1][0]],labels[k[1][1]] = labels[k[1][1]], labels[k[1][0]]
                    else:
                        labels[k[1]] = k[2]
    
        def _text(x, y, text, color):
            return self.ax.text(x, y, text, 
                    ha='center', fontsize=8, color=color,
                    bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.7))
            
        def arrow(source, target, color, text):
            # Desenha flechas baseadas nas direções
            x1, y1 = self.position[source] if isinstance(source, int) else source
            x2, y2 = self.position[target] if isinstance(target, int) else target
                    
            contents[(source, target)] = [self.ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                                        arrowprops=dict(arrowstyle='-|>', 
                                                        color='red',
                                                        lw=3,
                                                        alpha=0.8,
                                                        shrinkA=10, shrinkB=10))]
                    
            # Adiciona texto explicativo
            if text is not None:
                mid_x = (x1 + x2) / 2
                mid_y = (y1 + y2) / 2
                contents[(source, target)] += [_text(mid_x, mid_y + 0.3, text, color)]

        self.ax.clear()
        if self.title:
            self.ax.set_title(self.title)
        self.xlim = (min(self.xlim[0], min(self.position[x][0] for x in self.position)-1), 
                     max(self.xlim[1], max(self.position[x][0] for x in self.position)+1))
        self.ylim = (min(self.ylim[0], min(self.position[x][1] for x in self.position)-1), 
                     max(self.ylim[1], max(self.position[x][1] for x in self.position)+1))
        self.ax.set_xlim(*self.xlim)
        self.ax.set_ylim(*self.ylim)
        #self.ax.set_aspect('equal')
        self.ax.axis('off')

        contents = dict()
        self.G = nx.Graph()
        
        # Adiciona nós e arestas
        nodes, edges, labels = [], [], self.labels
        for k in self.actions[:frame + 1]:
            if isinstance(k, tuple):
                parse([k])
            else:
                parse(k)
        self.G.add_nodes_from(nodes)
        self.G.add_edges_from(edges)
        
        # Usa APENAS as posições definidas manualmente
        current_pos = {node: self.position[node] for node in self.G.nodes()}
        current_labels = {node: labels[node] for node in self.G.nodes() if node in labels} if labels else None
        
        nx.draw(self.G, current_pos, ax=self.ax, labels=current_labels, with_labels=True, 
                node_color=self.node_colors, node_size=500, font_size=12,
                edge_color=self.edge_colors, width=2)
        
        #self.ax.grid(True, alpha=0.3)

    def show(self):
        print('Iniciando animação...')
        ani = FuncAnimation(self.fig, self.update, frames=len(self.actions), interval=self.timestep, repeat=self.repeat)
        plt.show()
        return ani

if __name__ == "__main__":
    anim = Animate(*Tree().create(64))
    anim.show()
