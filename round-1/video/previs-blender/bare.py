import sys; sys.argv = ["post.py", "v05"]
import post
for name, out, tilt in [("hallway","b01b",-1.2),("exterior_night","b01a",0),("nurse","b02",0.6),("team","b11b",0),("exterior_dawn","b11a",0),("itdesk","b07",0.8)]:
    post.phone_look(post.load(name), tilt, hash(name) % 100).save(f"/home/user/stills/public/img/{out}.png")
    print(out)
