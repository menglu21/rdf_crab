import ROOT
import os, sys
from PhysicsTools.NanoAODTools.postprocessing.utils.crabhelper import inputFiles

fin=inputFiles()
print("IN run.py, input files:",fin)

ROOT.gInterpreter.Declare("""
#include <Math/Vector4D.h>
#include <cmath>

using namespace ROOT::VecOps;
using namespace ROOT::Math;
using namespace std;

struct PhiCandidate {
    double m_gg;    
    double m_total;
    bool found;
};

PhiCandidate select_phi_chain(
    RVec<float>& gp, RVec<float>& ge, RVec<float>& gphi, RVec<float>& gm,
    RVec<float>& mp, RVec<float>& me, RVec<float>& mphi, RVec<float>& mm, RVec<int>& mq) {
    
    double TARGET_ETA = 0.54786;
    double TARGET_PHI = 1.01946;
    
    PhiCandidate best = {0, 0, false};
    double min_eta_diff = 999.0;
    int best_g1 = -1, best_g2 = -1;

    int ng = gp.size();
    if (ng < 2) return best;
    for (int i = 0; i < ng; ++i) {
        for (int j = i + 1; j < ng; ++j) {
            PtEtaPhiMVector v1(gp[i], ge[i], gphi[i], gm[i]);
            PtEtaPhiMVector v2(gp[j], ge[j], gphi[j], gm[j]);
            double m_gg = (v1 + v2).M();
            if (std::abs(m_gg - TARGET_ETA) < min_eta_diff) {
                min_eta_diff = std::abs(m_gg - TARGET_ETA);
                best.m_gg = m_gg;
                best_g1 = i; best_g2 = j;
            }
        }
    }

    int nmu = mp.size();
    if (nmu < 2 || best_g1 == -1) return best;
    
    double min_phi_diff = 999.0;
    PtEtaPhiMVector v_eta = PtEtaPhiMVector(gp[best_g1], ge[best_g1], gphi[best_g1], gm[best_g1]) +
                            PtEtaPhiMVector(gp[best_g2], ge[best_g2], gphi[best_g2], gm[best_g2]);

    for (int i = 0; i < nmu; ++i) {
        for (int j = i + 1; j < nmu; ++j) {
            if (mq[i] * mq[j] < 0) { // Opposite Sign
                PtEtaPhiMVector v_mu1(mp[i], me[i], mphi[i], mm[i]);
                PtEtaPhiMVector v_mu2(mp[j], me[j], mphi[j], mm[j]);
                double m_total = (v_eta + v_mu1 + v_mu2).M();
                if (std::abs(m_total - TARGET_PHI) < min_phi_diff) {
                    min_phi_diff = std::abs(m_total - TARGET_PHI);
                    best.m_total = m_total;
                    best.found = true;
                }
            }
        }
    }
//    std::cout<<best.m_total<<std::endl;
    return best;
}
""")

def run():

    df = ROOT.RDataFrame("Events", fin)
#    print("Columns in file:", df.GetColumnNames(), flush=True)

    df_ana = df.Define("PhiRes", """select_phi_chain(
        ScoutingPhoton_pt, ScoutingPhoton_eta, ScoutingPhoton_phi, ScoutingPhoton_m,
        ScoutingMuon_pt, ScoutingMuon_eta, ScoutingMuon_phi, ScoutingMuon_m, ScoutingMuon_charge
    )""")
    
    df_final = df_ana.Filter("PhiRes.found == true") \
                     .Define("m_gg", "PhiRes.m_gg") \
                     .Define("m_eta_mumu", "PhiRes.m_total")

    fout = ROOT.TFile("output.root","recreate")
    df_final.Snapshot("Events", "output.root", ["m_gg", "m_eta_mumu"])

if __name__ == "__main__":
    print('Start!!!')
    run()
    print('END!!!')
