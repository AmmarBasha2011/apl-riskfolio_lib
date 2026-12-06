"""مولّد تلقائياً — مكتبة riskfolio_lib لـ APL.

مكتبة riskfolio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية riskfolio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RISKFOLIO_LIB_FUNCS = {
    "ريسكفوليو_سرك_DBHT_DBH_تس": "riskfolio.src.DBHT.DBHTs",
    "ريسكفوليو_سرك_DBHT_PMFG_T_2_س": "riskfolio.src.DBHT.PMFG_T2s",
    "ريسكفوليو_سرك_DBHT_ادج_كليق": "riskfolio.src.DBHT.AdjCliq",
    "ريسكفوليو_سرك_DBHT_بريدث": "riskfolio.src.DBHT.breadth",
    "ريسكفوليو_سرك_DBHT_بوبل_كلوستير_8_س": "riskfolio.src.DBHT.BubbleCluster8s",
    "ريسكفوليو_سرك_DBHT_بوبل_ميمبير": "riskfolio.src.DBHT.BubbleMember",
    "ريسكفوليو_سرك_DBHT_بوبل_هيرارتشي": "riskfolio.src.DBHT.BubbleHierarchy",
    "ريسكفوليو_سرك_DBHT_بويلد_هيرارتشي": "riskfolio.src.DBHT.BuildHierarchy",
    "ريسكفوليو_سرك_DBHT_ج_لو_جو": "riskfolio.src.DBHT.j_LoGo",
    "ريسكفوليو_سرك_DBHT_جد_ديسجوينت": "riskfolio.src.DBHT.FindDisjoint",
    "ريسكفوليو_سرك_DBHT_ديريكت_هب": "riskfolio.src.DBHT.DirectHb",
    "ريسكفوليو_سرك_DBHT_ديستانك_وي": "riskfolio.src.DBHT.distance_wei",
    "ريسكفوليو_سرك_DBHT_ديندرو_كونستروكت": "riskfolio.src.DBHT.DendroConstruct",
    "ريسكفوليو_سرك_DBHT_كليق_هيرارتشي_تري_2_س": "riskfolio.src.DBHT.CliqHierarchyTree2s",
    "ريسكفوليو_سرك_DBHT_كليكوي_3": "riskfolio.src.DBHT.clique3",
    "ريسكفوليو_سرك_DBHT_لينكاج_فونكتيون": "riskfolio.src.DBHT.LinkageFunction",
    "ريسكفوليو_سرك_DBHT_هيرارتشي_كونستروكت_4_س": "riskfolio.src.DBHT.HierarchyConstruct4s",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_بلوك_فيك_بق": "riskfolio.src.AuxFunctions.block_vec_pq",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_تو_ديف_جاب_حالة": "riskfolio.src.AuxFunctions.two_diff_gap_stat",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_جد_أقصى_يفال": "riskfolio.src.AuxFunctions.findMaxEval",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_جلب_PCA": "riskfolio.src.AuxFunctions.getPCA",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_دكور": "riskfolio.src.AuxFunctions.dcorr",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_دكور_ماتريكس": "riskfolio.src.AuxFunctions.dcorr_matrix",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_دينويس_كوف": "riskfolio.src.AuxFunctions.denoiseCov",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_دينويسيد_كور": "riskfolio.src.AuxFunctions.denoisedCorr",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_راوند_قيم": "riskfolio.src.AuxFunctions.round_values",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_ستد_سيلهاويت_سكور": "riskfolio.src.AuxFunctions.std_silhouette_score",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_شرينك_كور": "riskfolio.src.AuxFunctions.shrinkCorr",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_فار_معلومات_ماتريكس": "riskfolio.src.AuxFunctions.var_info_matrix",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_فيت_KDE": "riskfolio.src.AuxFunctions.fitKDE",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_ك_يغ": "riskfolio.src.AuxFunctions.k_eigh",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_كوديب_ديست": "riskfolio.src.AuxFunctions.codep_dist",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_كور_2_كوف": "riskfolio.src.AuxFunctions.corr2cov",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_كوف_2_كور": "riskfolio.src.AuxFunctions.cov2corr",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_كوف_ريتورنس": "riskfolio.src.AuxFunctions.cov_returns",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_كوف_فيكس": "riskfolio.src.AuxFunctions.cov_fix",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_كولور_قائمة": "riskfolio.src.AuxFunctions.color_list",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_لتدي_ماتريكس": "riskfolio.src.AuxFunctions.ltdi_matrix",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_مب_PDF": "riskfolio.src.AuxFunctions.mpPDF",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_موتوال_معلومات_ماتريكس": "riskfolio.src.AuxFunctions.mutual_info_matrix",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_نوم_بينس": "riskfolio.src.AuxFunctions.numBins",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_هل_بوس_ديف": "riskfolio.src.AuxFunctions.is_pos_def",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_ويغتس_ديسكريتيزيتيون": "riskfolio.src.AuxFunctions.weights_discretizetion",
    "ريسكفوليو_سرك_اوكس_فونكتيونس_ير_PD_فس": "riskfolio.src.AuxFunctions.errPDFs",
    "ريسكفوليو_سرك_بارامس_يستيماتيون_PCR": "riskfolio.src.ParamsEstimation.PCR",
    "ريسكفوليو_سرك_بارامس_يستيماتيون_اوجمينتيد_بلاك_ليتيرمان": "riskfolio.src.ParamsEstimation.augmented_black_litterman",
    "ريسكفوليو_سرك_بارامس_يستيماتيون_باكوارد_ريجريسيون": "riskfolio.src.ParamsEstimation.backward_regression",
    "ريسكفوليو_سرك_بارامس_يستيماتيون_بلاك_ليتيرمان": "riskfolio.src.ParamsEstimation.black_litterman",
    "ريسكفوليو_سرك_بارامس_يستيماتيون_بلاك_ليتيرمان_بيسيان": "riskfolio.src.ParamsEstimation.black_litterman_bayesian",
    "ريسكفوليو_سرك_بارامس_يستيماتيون_بوتسترابينج": "riskfolio.src.ParamsEstimation.bootstrapping",
    "ريسكفوليو_سرك_بارامس_يستيماتيون_ريسك_فاكتورس": "riskfolio.src.ParamsEstimation.risk_factors",
    "ريسكفوليو_سرك_بارامس_يستيماتيون_فوروارد_ريجريسيون": "riskfolio.src.ParamsEstimation.forward_regression",
    "ريسكفوليو_سرك_بارامس_يستيماتيون_كوفار_ماتريكس": "riskfolio.src.ParamsEstimation.covar_matrix",
    "ريسكفوليو_سرك_بارامس_يستيماتيون_كوكورت_ماتريكس": "riskfolio.src.ParamsEstimation.cokurt_matrix",
    "ريسكفوليو_سرك_بارامس_يستيماتيون_لودينجس_ماتريكس": "riskfolio.src.ParamsEstimation.loadings_matrix",
    "ريسكفوليو_سرك_بارامس_يستيماتيون_متوسط_فيكتور": "riskfolio.src.ParamsEstimation.mean_vector",
    "ريسكفوليو_سرك_بارامس_يستيماتيون_نورمال_سيمولاتيون": "riskfolio.src.ParamsEstimation.normal_simulation",
    "ريسكفوليو_سرك_بارامس_يستيماتيون_ينتروبي_بولينج": "riskfolio.src.ParamsEstimation.entropy_pooling",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_بار": "riskfolio.src.PlotFunctions.plot_bar",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_برينسون_اتريبوتيون": "riskfolio.src.PlotFunctions.plot_BrinsonAttribution",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_بي": "riskfolio.src.PlotFunctions.plot_pie",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_تابل": "riskfolio.src.PlotFunctions.plot_table",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_دراودون": "riskfolio.src.PlotFunctions.plot_drawdown",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_ديندروجرام": "riskfolio.src.PlotFunctions.plot_dendrogram",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_ريسك_كون": "riskfolio.src.PlotFunctions.plot_risk_con",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_سيريس": "riskfolio.src.PlotFunctions.plot_series",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_عامل_ريسك_كون": "riskfolio.src.PlotFunctions.plot_factor_risk_con",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_فرونتير": "riskfolio.src.PlotFunctions.plot_frontier",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_فرونتير_اري": "riskfolio.src.PlotFunctions.plot_frontier_area",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_كلوستيرس": "riskfolio.src.PlotFunctions.plot_clusters",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_كلوستيرس_نيتورك": "riskfolio.src.PlotFunctions.plot_clusters_network",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_كلوستيرس_نيتورك_الوكاتيون": "riskfolio.src.PlotFunctions.plot_clusters_network_allocation",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_مدى": "riskfolio.src.PlotFunctions.plot_range",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_نيتورك": "riskfolio.src.PlotFunctions.plot_network",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_نيتورك_الوكاتيون": "riskfolio.src.PlotFunctions.plot_network_allocation",
    "ريسكفوليو_سرك_بلوت_فونكتيونس_بلوت_هيست": "riskfolio.src.PlotFunctions.plot_hist",
    "ريسكفوليو_سرك_جيربير_ستاتيستيك_جيربير_كوف_حالة_0": "riskfolio.src.GerberStatistic.gerber_cov_stat0",
    "ريسكفوليو_سرك_جيربير_ستاتيستيك_جيربير_كوف_حالة_1": "riskfolio.src.GerberStatistic.gerber_cov_stat1",
    "ريسكفوليو_سرك_جيربير_ستاتيستيك_جيربير_كوف_حالة_2": "riskfolio.src.GerberStatistic.gerber_cov_stat2",
    "ريسكفوليو_سرك_ريبورتس_جوبيتير_ريبورت": "riskfolio.src.Reports.jupyter_report",
    "ريسكفوليو_سرك_ريبورتس_يكسيل_ريبورت": "riskfolio.src.Reports.excel_report",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_ADD_ابس": "riskfolio.src.RiskFunctions.ADD_Abs",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_ADD_ريل": "riskfolio.src.RiskFunctions.ADD_Rel",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_CVRG": "riskfolio.src.RiskFunctions.CVRG",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_C_دا_R_ابس": "riskfolio.src.RiskFunctions.CDaR_Abs",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_C_دا_R_ريل": "riskfolio.src.RiskFunctions.CDaR_Rel",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_C_فا_R_هيست": "riskfolio.src.RiskFunctions.CVaR_Hist",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_EVRG": "riskfolio.src.RiskFunctions.EVRG",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_E_دا_R_ابس": "riskfolio.src.RiskFunctions.EDaR_Abs",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_E_دا_R_ريل": "riskfolio.src.RiskFunctions.EDaR_Rel",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_E_فا_R_هيست": "riskfolio.src.RiskFunctions.EVaR_Hist",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_GMD": "riskfolio.src.RiskFunctions.GMD",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_LPM": "riskfolio.src.RiskFunctions.LPM",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_L_مومينت": "riskfolio.src.RiskFunctions.L_Moment",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_L_مومينت_CRM": "riskfolio.src.RiskFunctions.L_Moment_CRM",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_MAD": "riskfolio.src.RiskFunctions.MAD",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_MDD_ابس": "riskfolio.src.RiskFunctions.MDD_Abs",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_MDD_ريل": "riskfolio.src.RiskFunctions.MDD_Rel",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_NEA": "riskfolio.src.RiskFunctions.NEA",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_RG": "riskfolio.src.RiskFunctions.RG",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_RL_دا_R_ابس": "riskfolio.src.RiskFunctions.RLDaR_Abs",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_RL_دا_R_ريل": "riskfolio.src.RiskFunctions.RLDaR_Rel",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_RL_فا_R_هيست": "riskfolio.src.RiskFunctions.RLVaR_Hist",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_RVRG": "riskfolio.src.RiskFunctions.RVRG",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_TG": "riskfolio.src.RiskFunctions.TG",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_TGRG": "riskfolio.src.RiskFunctions.TGRG",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_UCI_ابس": "riskfolio.src.RiskFunctions.UCI_Abs",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_UCI_ريل": "riskfolio.src.RiskFunctions.UCI_Rel",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_VRG": "riskfolio.src.RiskFunctions.VRG",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_WR": "riskfolio.src.RiskFunctions.WR",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_برينسون_اتريبوتيون": "riskfolio.src.RiskFunctions.BrinsonAttribution",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_دا_R_ابس": "riskfolio.src.RiskFunctions.DaR_Abs",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_دا_R_ريل": "riskfolio.src.RiskFunctions.DaR_Rel",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_ريسك_كونتريبوتيون": "riskfolio.src.RiskFunctions.Risk_Contribution",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_ريسك_مارجين": "riskfolio.src.RiskFunctions.Risk_Margin",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_سيمي_ديفياتيون": "riskfolio.src.RiskFunctions.SemiDeviation",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_سيمي_كورتوسيس": "riskfolio.src.RiskFunctions.SemiKurtosis",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_شارب": "riskfolio.src.RiskFunctions.Sharpe",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_شارب_ريسك": "riskfolio.src.RiskFunctions.Sharpe_Risk",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_فا_R_هيست": "riskfolio.src.RiskFunctions.VaR_Hist",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_فاكتورس_ريسك_كونتريبوتيون": "riskfolio.src.RiskFunctions.Factors_Risk_Contribution",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_كورتوسيس": "riskfolio.src.RiskFunctions.Kurtosis",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_يفين_سيمي_مومينت": "riskfolio.src.RiskFunctions.EvenSemiMoment",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_يفين_مومينت": "riskfolio.src.RiskFunctions.EvenMoment",
    "ريسكفوليو_سرك_ريسك_فونكتيونس_ينتروبيك_RM": "riskfolio.src.RiskFunctions.Entropic_RM",
    "ريسكفوليو_سرك_كونسترينتس_فونكتيونس_اسيتس_عروض": "riskfolio.src.ConstraintsFunctions.assets_views",
    "ريسكفوليو_سرك_كونسترينتس_فونكتيونس_اسيتس_كلوستيرس": "riskfolio.src.ConstraintsFunctions.assets_clusters",
    "ريسكفوليو_سرك_كونسترينتس_فونكتيونس_اسيتس_كونسترينتس": "riskfolio.src.ConstraintsFunctions.assets_constraints",
    "ريسكفوليو_سرك_كونسترينتس_فونكتيونس_ريسك_كونسترينت": "riskfolio.src.ConstraintsFunctions.risk_constraint",
    "ريسكفوليو_سرك_كونسترينتس_فونكتيونس_ريلاتيد_اسيتس": "riskfolio.src.ConstraintsFunctions.related_assets",
    "ريسكفوليو_سرك_كونسترينتس_فونكتيونس_سينتراليتي_فيكتور": "riskfolio.src.ConstraintsFunctions.centrality_vector",
    "ريسكفوليو_سرك_كونسترينتس_فونكتيونس_فاكتورس_عروض": "riskfolio.src.ConstraintsFunctions.factors_views",
    "ريسكفوليو_سرك_كونسترينتس_فونكتيونس_فاكتورس_كونسترينتس": "riskfolio.src.ConstraintsFunctions.factors_constraints",
    "ريسكفوليو_سرك_كونسترينتس_فونكتيونس_كلوستيرس_ماتريكس": "riskfolio.src.ConstraintsFunctions.clusters_matrix",
    "ريسكفوليو_سرك_كونسترينتس_فونكتيونس_كونيكتيد_اسيتس": "riskfolio.src.ConstraintsFunctions.connected_assets",
    "ريسكفوليو_سرك_كونسترينتس_فونكتيونس_كونيكتيون_ماتريكس": "riskfolio.src.ConstraintsFunctions.connection_matrix",
    "ريسكفوليو_سرك_كونسترينتس_فونكتيونس_متوسط_سينتراليتي": "riskfolio.src.ConstraintsFunctions.average_centrality",
    "ريسكفوليو_سرك_كونسترينتس_فونكتيونس_هرب_كونسترينتس": "riskfolio.src.ConstraintsFunctions.hrp_constraints",
    "ريسكفوليو_سرك_كونسترينتس_فونكتيونس_ينتروبي_بولينج_عروض": "riskfolio.src.ConstraintsFunctions.entropy_pooling_views",
    "ريسكفوليو_سرك_كونسترينتس_فونكتيونس_ينتيجير_كونسترينتس": "riskfolio.src.ConstraintsFunctions.integer_constraints",
    "ريسكفوليو_سرك_وا_ويغتس_وا_تج": "riskfolio.src.OwaWeights.owa_tg",
    "ريسكفوليو_سرك_وا_ويغتس_وا_تجرج": "riskfolio.src.OwaWeights.owa_tgrg",
    "ريسكفوليو_سرك_وا_ويغتس_وا_جمد": "riskfolio.src.OwaWeights.owa_gmd",
    "ريسكفوليو_سرك_وا_ويغتس_وا_رج": "riskfolio.src.OwaWeights.owa_rg",
    "ريسكفوليو_سرك_وا_ويغتس_وا_كفار": "riskfolio.src.OwaWeights.owa_cvar",
    "ريسكفوليو_سرك_وا_ويغتس_وا_كفرج": "riskfolio.src.OwaWeights.owa_cvrg",
    "ريسكفوليو_سرك_وا_ويغتس_وا_ل_مومينت": "riskfolio.src.OwaWeights.owa_l_moment",
    "ريسكفوليو_سرك_وا_ويغتس_وا_ل_مومينت_كرم": "riskfolio.src.OwaWeights.owa_l_moment_crm",
    "ريسكفوليو_سرك_وا_ويغتس_وا_ور": "riskfolio.src.OwaWeights.owa_wr",
    "ريسكفوليو_سرك_وا_ويغتس_وا_وكفار": "riskfolio.src.OwaWeights.owa_wcvar",
    "ريسكفوليو_سرك_وا_ويغتس_وا_وكفرج": "riskfolio.src.OwaWeights.owa_wcvrg",
    "ريسكفوليو_يكستيرنال_كبفونكتيونس_د_كور": "riskfolio.external.cppfunctions.d_corr",
    "ريسكفوليو_يكستيرنال_كبفونكتيونس_د_كور_ماتريكس": "riskfolio.external.cppfunctions.d_corr_matrix",
    "ريسكفوليو_يكستيرنال_كبفونكتيونس_دوبليكاتيون_سوماتيون_ماتريكس": "riskfolio.external.cppfunctions.duplication_summation_matrix",
    "ريسكفوليو_يكستيرنال_كبفونكتيونس_دوبليكاتيون_ماتريكس": "riskfolio.external.cppfunctions.duplication_matrix",
    "ريسكفوليو_يكستيرنال_كبفونكتيونس_دوبليكاتيون_يليميناتيون_ماتريكس": "riskfolio.external.cppfunctions.duplication_elimination_matrix",
    "ريسكفوليو_يكستيرنال_كبفونكتيونس_ريسيدوالس_كوسكيونيس_فم": "riskfolio.external.cppfunctions.residuals_coskewness_fm",
    "ريسكفوليو_يكستيرنال_كبفونكتيونس_ريسيدوالس_كوكورتوسيس_فم": "riskfolio.external.cppfunctions.residuals_cokurtosis_fm",
    "ريسكفوليو_يكستيرنال_كبفونكتيونس_سيمي_كوسكيونيس_ماتريكس": "riskfolio.external.cppfunctions.semi_coskewness_matrix",
    "ريسكفوليو_يكستيرنال_كبفونكتيونس_سيمي_كوفاريانك_ماتريكس": "riskfolio.external.cppfunctions.semi_covariance_matrix",
    "ريسكفوليو_يكستيرنال_كبفونكتيونس_سيمي_كوكورتوسيس_ماتريكس": "riskfolio.external.cppfunctions.semi_cokurtosis_matrix",
    "ريسكفوليو_يكستيرنال_كبفونكتيونس_كوسكيونيس_ماتريكس": "riskfolio.external.cppfunctions.coskewness_matrix",
    "ريسكفوليو_يكستيرنال_كبفونكتيونس_كوفاريانك_ماتريكس": "riskfolio.external.cppfunctions.covariance_matrix",
    "ريسكفوليو_يكستيرنال_كبفونكتيونس_كوكورتوسيس_ماتريكس": "riskfolio.external.cppfunctions.cokurtosis_matrix",
    "ريسكفوليو_يكستيرنال_كبفونكتيونس_كوموتاتيون_ماتريكس": "riskfolio.external.cppfunctions.commutation_matrix",
}

RISKFOLIO_LIB_CONSTS = {
}

IMPORT_MODULES = ['riskfolio', 'riskfolio.external.cppfunctions', 'riskfolio.src.AuxFunctions', 'riskfolio.src.ConstraintsFunctions', 'riskfolio.src.DBHT', 'riskfolio.src.GerberStatistic', 'riskfolio.src.HCPortfolio', 'riskfolio.src.OwaWeights', 'riskfolio.src.ParamsEstimation', 'riskfolio.src.PlotFunctions', 'riskfolio.src.Portfolio', 'riskfolio.src.Reports', 'riskfolio.src.RiskFunctions']
IMPORT_CHECK = r"(?<![\w.])(?:riskfolio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RISKFOLIO_LIB_HELP = [
    "# riskfolio_lib - مكتبة riskfolio للغة APL",
]

_RISKFOLIO_LIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _riskfolio_lib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RISKFOLIO_LIB_CONSTS:
        return RISKFOLIO_LIB_CONSTS[word]
    if word in RISKFOLIO_LIB_FUNCS:
        return RISKFOLIO_LIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RISKFOLIO_LIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RISKFOLIO_LIB_TOKEN.sub(_riskfolio_lib_replace, text)
