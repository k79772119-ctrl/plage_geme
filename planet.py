from ursina import *
app = Ursina ()
planet = Entity(model="sphere", texture= "earth.png", scale=3)
healthy = 100000
infected = 1
cure = 0
dna = 0
speed = 2
timer = 0
info = Text (text = "start", position=(-0.85,0.45), scale=1.2)
def update ():
    global healthy, infected, cure, dna, timer
    planet.rotation_y += 15 * time.dt 
    timer += time.dt
    if timer >= 1:
        timer = 0 
        if healthy > 0 and cure < 100:
            healthy -= infected
            infected *= speed
            if healthy < 0:
                healthy = 0 
                infected = 100000
            dna += 2
            cure += 3 
            info.text = f"healthy : {healthy} i infected : {infected} i cure : {cure} i DNA : { dna}"
            if cure >= 100 : 
                info.text = "cure is ready! you lose."
            elif healthy == 0:
                info.text = "everyone infected! you win!"
def upgrade():
    global dna, speed
    if dna >= 5:
        dna -= 5
        speed += 1
btn = Button (text="upgrade (5 DNA)", scale=(0.35 , 0.08),position=(0,-0.4)) 
btn.on_click = upgrade
window.color = color.black
app.run()
