#!/usr/bin/env python3
import os
from PhysicsTools.NanoAODTools.postprocessing.framework.postprocessor import *

# this takes care of converting the input files from CRAB
from PhysicsTools.NanoAODTools.postprocessing.utils.crabhelper import inputFiles, runsAndLumis
from PhysicsTools.NanoAODTools.postprocessing.examples.exampleModule import *

p = PostProcessor(".",
                  inputFiles(),
                  "",
                  modules=[exampleModuleConstr()],
                  provenance=True,
                  fwkJobReport=True,
                  jsonInput=runsAndLumis(),
                  outputbranchsel="keep_and_drop.txt")
p.run()

# Do Nothing

print("DONE")
