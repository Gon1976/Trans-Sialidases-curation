#!/usr/bin/python
# -*- coding: utf-8 -*-



# usage: gonza.py lista_ids multifasta 



##############
## IMPORTAR ##
##############

import sys
import string,time
from Bio import SeqIO


##########
## BODY ##
##########

lista_ids = list(open(sys.argv[1],"r"))


print("Loading reads")
start_time = time.time()
records = SeqIO.index(sys.argv[2],"fasta")
print(str(time.time()-start_time) + " seconds required to index fasta file")

start_time = time.time()
output = open(sys.argv[2]+"_new", "w")
for read in lista_ids:
    SeqIO.write(records[read.rstrip()],output,"fasta")

print(str(time.time()-start_time) + " seconds required to extract fasta file")

