from PIL import Image, ImageDraw, ImageFont
import sys
labels=[("v01a","1a. Night: real hospital outside (0:00)"),("v01b","1b. The AI walks the hospital (0:03)"),
("v02","2. The attack hits (0:18)"),("n03","3. The problem, in numbers (0:33)"),
("r03","4. The clue: AI leaves a trail (0:58)"),("v05","5. Our idea on a whiteboard (1:10)"),
("r05a","6a. The swarm arrives (1:25)"),("r05b","6b. Spot the AI (1:39)"),
("r05c","6c. Bait that adapts (1:53)"),("r05d","6d. The lure checker (2:07)"),
("r05e","6e. The swarm takes the bait (2:21)"),("v07","7. 7 AM: the IT person (2:35)"),
("r06","7b. The report (2:42)"),("v08","8. How a hospital uses it (2:50)"),
("r07","9. Why it's new (3:03)"),("r08","9b. Real checker run (3:10)"),
("n10","10. Outside voice (3:18)"),("v11a","11a. Morning: same spot (3:28)"),("v11b","11b. Team close (3:36)")]
W,H,CAP,G=960,540,60,20
cols=2; rows=(len(labels)+1)//2
font=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf",34)
sheet=Image.new("RGB",(cols*W+(cols-1)*G,rows*(H+CAP)),"white")
d=ImageDraw.Draw(sheet)
for i,(k,l) in enumerate(labels):
    x=(i%cols)*(W+G); y=(i//cols)*(H+CAP)
    d.text((x+12,y+12),l,fill="black",font=font)
    sheet.paste(Image.open(f"out/{k}.png").convert("RGB").resize((W,H),Image.LANCZOS),(x,y+CAP))
sheet.save(sys.argv[1],quality=88); print(sheet.size)
