from PIL import Image, ImageDraw, ImageFont
import sys
labels=[("r01","1. Cold open: 3 AM (0:00)"),("r02","2. The threat is real (0:12)"),("r03","3. The clue: AI leaves a trail (0:40)"),("r04","4. Our idea in one picture (0:55)"),("r05a","5a. The swarm arrives (1:15)"),("r05b","5b. Spot the AI, guess the model (1:30)"),("r05c","5c. The defender writes new bait (1:45)"),("r05d","5d. The lure checker (2:05)"),("r05e","5e. The swarm takes the bait (2:25)"),("r06","6. The report: who gets what (2:45)"),("r07","7. Why it's new, where we stop (3:05)"),("r08","8. Our first real result (3:25)"),("r09","9. Next steps and close (3:38)")]
W,H,CAP,G=960,540,60,20
cols=2; rows=(len(labels)+1)//2
font=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf",34)
sheet=Image.new("RGB",(cols*W+(cols-1)*G,rows*(H+CAP)),"white")
d=ImageDraw.Draw(sheet)
for i,(k,l) in enumerate(labels):
    x=(i%cols)*(W+G); y=(i//cols)*(H+CAP)
    d.text((x+12,y+12),l,fill="black",font=font)
    im=Image.open(f"out/{k}.png").convert("RGB").resize((W,H),Image.LANCZOS)
    sheet.paste(im,(x,y+CAP))
sheet.save(sys.argv[1],quality=88)
print(sheet.size)
