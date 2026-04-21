test works using CMSSW_15_0_8 at lxplus9.
under CMSSW_15_0_8/src, do "git cms-addpkg PhysicsTools/NanoAODTools".
modify PhysicsTools/NanoAODTools/python/postprocessing/examples/exampleModule.py correspondingly;
also comment out "JobNumber = sys.argv[1]" in PhysicsTools/NanoAODTools/python/postprocessing/utils/crabhelper.py
