from turtle import color
from xml.dom.minidom import Entity

from ursina import * # type: ignore

app = Ursina() # type: ignore

# chão
floor = Entity(model='plane', scale=(20,1,20), color=color.light_gray, collider='box')

# paredes
walls = [
    Entity(model='cube', scale=(20,5,0.2), position=(0,2.5,-10), color=color.dark_gray, collider='box'),
    Entity(model='cube', scale=(20,5,0.2), position=(0,2.5,10), color=color.dark_gray, collider='box'),
    Entity(model='cube', scale=(0.2,5,20), position=(-10,2.5,0), color=color.dark_gray, collider='box'),
    Entity(model='cube', scale=(0.2,5,20), position=(10,2.5,0), color=color.dark_gray, collider='box'),
]

# classe de objeto arrastável
class DragObject(Entity):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.collider = 'box'
        self.dragging = False

    def input(self, key):
        if self.hovered:
            if key == 'left mouse down':
                self.dragging = True
            elif key == 'left mouse up':
                self.dragging = False

    def update(self):
        if self.dragging and mouse.world_point: # type: ignore
            # trava no chão (eixo Y fixo)
            self.x = mouse.world_point.x # type: ignore
            self.z = mouse.world_point.z # type: ignore

# prateleiras
for i in range(5):
    DragObject(
        model='cube', 
        scale=(1,2,0.5), 
        position=(i * 2 - 4, 1, 5), 
        color=color.blue
    )