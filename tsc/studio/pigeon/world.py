import sys,os;H0=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(H0,'..','eng'),os.path.join(H0,'..')]
from wl import *
from sets import load
if __name__=='__main__':main({'air':load('s21','air'),'gaon':load('s41','gaon'),'nite':load('s25','nite'),'kit':load('s19','kit'),'desk':load('s23','desk'),'quad':load('s36','quad'),'maidan':load('s37','maidan'),'park':load('s26','park')},None,samples=5)
