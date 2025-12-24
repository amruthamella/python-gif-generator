import imageio.v2 as imageio

frames = []

frames.append(imageio.imread("frame1.png"))
frames.append(imageio.imread("frame2.png"))
frames.append(imageio.imread("frame3.png"))

imageio.mimsave("morning_routine.gif", frames, duration=0.12)

print("GIF created successfully!")
