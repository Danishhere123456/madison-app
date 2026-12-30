from PIL import Image
a=[Image.open(f'/home/claude/madison/hol/{n}.webp') for n in('ramadan','fitr','adha','mawlid')];w,h=a[0].size;o=Image.new('RGB',(w*2,h*2))
for i,x in enumerate(a):o.paste(x,((i%2)*w,(i//2)*h))
o.save('/tmp/hol.png')
