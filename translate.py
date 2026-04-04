# -*- coding: utf-8 -*-
import sys
from workflow import Workflow3

def main(wf):
    query = wf.args[0] if wf.args else ''
    wf.send_feedback()

if __name__ == '__main__':
    wf = Workflow3()
    wf.run(main)
