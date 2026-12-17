"""Legible stand and window type. Original settings of known food categories.
No speculative prices, opening times, seasonal items or advertisements.
"""
from craft import *
from mixed_type import print_line
def register(m,x,y,z,span,tone='Old gilt'):
    k=span*.046
    for s in (-1,1):
        m.box((x+s*span*.281,y,z),(span*.411,.0013,min(.0037,k*.18)),tone)
        m.box((x+s*.064*span,y-.001,z),(k*.496,.0015,k*.496),tone,0,rotate(pi*.25))
    m.box((x,y,z),(k,.0015,k),tone,0,rotate(pi*.25))
def notice(m,x,y,z,w,h,edition='silver',white=False):
    accent='Bordeaux'if white else 'Old gilt'
    body='Black' if white else 'Vellum'
    if edition=='concerto':
        title='Caffè Concerto';sub='W H I T E H A L L'
        lines=[('Breakfast',2),('Lunch',2),('Afternoon Tea',6),('Dinner',2)]
    elif edition=='shades':
        title='The Old Shades';sub='37  WHITEHALL'
        lines=[('Sunday Roasts',6),('Ales',2),('Bitter',2),('Craft Lagers',2)]
    elif edition=='guards':
        title='Horse & Guardsman';sub='16 - 18  WHITEHALL'
        lines=[('Pub Classics',2),('Sandwiches',6),('Sunday Roasts',6),('Ales',2)]
    elif edition=='cask':
        title='CASK';sub='SILVER CROSS'
        lines=[('Steak & Ale Pie',2),('Fish & Chips',6),('Pub Classics',2),('Sunday Roast',6)]
    else:
        title='Silver Cross';sub='W H I T E H A L L'
        lines=[('Small Plates',2),('Fish & Chips',6),('Steak & Ale Pie',6),('Pub Classics',2)]
    with basis(m,x,y,z):
        print_line(m,title,0,-.0048,h*.372,w*.94,h*.133,accent if edition!='shades' else body,7 if edition=='concerto' else 4 if edition=='shades'else 0,16)
        print_line(m,sub,0,-.0042,h*.24,w*.733,h*.045,body,3,62)
        register(m,0,-.003,h*.184,w*.876,accent)
        for j,(item,font)in enumerate(lines):
            print_line(m,item,0,-.0048,h*(.091-j*.13),w*(.89-j*.027),h*(.078 if j!=2 else .092),body,font,42)
        register(m,0,-.003,-h*.393,w*.638,accent)
        # Printer's small corner brackets, separated from the rule.
        if w>.271:
            for s,t in itertools.product((-1,1),repeat=2):
                m.box((s*w*.46,-.002,t*h*.461),(w*.083,.002,.0034),accent)
                m.box((s*w*.499,-.002,t*h*.431),(.0035,.002,h*.063),accent)
def page(m,x,y,z,w,h,bright=False,edition='silver'):
    shield(m,x,y,z,w,h,'Recess'if not bright else 'Vellum','Old oak','Old gilt',.023)
    if bright:
        m.box((x,y-.016,z),(w-.117,.009,h-.116),'Bone china',.003)
        m.box((x,y-.066,z+h*.5-.047),(w-.091,.053,.03),'Black bronze',.006)
        m.box((x,y-.063,z+h*.5-.065),(w-.113,.041,.011),'Lamp globe',.003)
    notice(m,x,y-.024,z,w-.128,h-.127,edition,bright)
