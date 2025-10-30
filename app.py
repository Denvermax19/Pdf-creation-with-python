from fpdf import FPDF

pdf=FPDF() # creating instance of "fpdf" class

pdf.add_page()  # creating the new page

pdf.set_font("Helvetica",'B',16)  # setting the font and others
# "B" ---> refers to Bold text
# 16 ---> refers to Font Size

pdf.cell(0,10,"Build LLMs from scratch", new_x="LMARGIN", new_y="NEXT", align="C") # setting Page Title
# 0,10 ---> shows the position
# "Attention is all YOU need" ---> Title
# new_x="LMARGIN" ---> line spacing
# new_y="NEXT" ---> next line
# align="C" ---> Center allignment

pdf.ln(5) # creating line space

pdf.set_font("Helvetica",'',12) # Setting the content page font style
# "" ---> refers to normal text
# 12 ---> font size


pdf.multi_cell(0,10, """During my childhood, I found great interest and joy in breaking down my
favorite toys and examining what was happening inside. Though it
makes me sad to think that I couldn't restore most of them to their
fittest condition again(I broke them beyond repair :( ), this habit made
me more and more fascinated with LEGOs. Finally, when I got my hands
on a LEGO toy, I realized the incredible details that its makers provide
for kids my age to learn, construct, and transform this bricky world.
As I grew up, my toys also changed and now I find myself in a job,
playing with LLMs (Large Language Models) that most people treat as
"black boxes". With DeepSeek, China, Donald Trump, and OpenAI
spinning the world now, it now makes perfect sense to understand
what LLMs are. In this article, we are gonna tear apart this "black box"
and by the end, you will be able to understand and examine LLMs and
other machine learning models layer by layer from a new perspective.
We will begin by familiarizing a few terms and then proceed to the real
surgery""")
# Adding body text

pdf.output("llms from scratch.pdf") # closing and sac=ving the pdf file