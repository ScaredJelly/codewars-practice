"""
Terminal Game - Create Hero Prototype

In this first kata in the series, you need to define a Hero prototype to be used in a terminal game.

The hero should have the following attributes:

attribute	                    value
name	                        user argument or 'Hero'
position	                    '00'
health                          100
damage	                        5
experience	                    0
"""


class Hero(object):
    def __init__(self, name='Hero', experience=0, health=100, position='00', damage=5):
        self.name = name
        self.experience = experience
        self.health = health
        self.position = position
        self.damage = damage


myHero = Hero()

print (myHero.name)
print (myHero.experience)
print (myHero.health)
print (myHero.position)
print (myHero.damage)