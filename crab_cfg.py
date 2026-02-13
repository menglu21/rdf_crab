from WMCore.Configuration import Configuration
config = Configuration()

config.section_("General")
config.General.requestName = 'PhiEtaMuMu_Scouting_v1'
config.General.transferOutputs = True

config.section_("JobType")
config.JobType.pluginName = 'Analysis'
config.JobType.psetName = 'PSet.py'
config.JobType.scriptExe = 'crab_script.sh'
config.JobType.inputFiles = ['run.py','crab_script.py','keep_and_drop.txt'] 
#config.JobType.outputFiles = ['output.root']

config.section_("Data")
config.Data.inputDataset = '/ScoutingPFRun3/Run2022C-ScoutNano-v1/NANOAOD'
config.Data.inputDBS = 'global'
config.Data.splitting = 'FileBased'
config.Data.unitsPerJob = 2
config.Data.totalUnits = 10
config.Data.outLFNDirBase = "/store/user/melu/"
config.Data.publication = False

config.section_("Site")
config.Site.storageSite = 'T2_CH_CERN'
