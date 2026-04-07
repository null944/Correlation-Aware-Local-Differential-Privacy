import sys
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
sys.path.append(ROOT)

import math
from utils.statistics import real_frequency,conditional_probs
import pandas as pd
import numpy as np
from core.perturbation import GRR,calibrate_parameters_grr
from core.aggregation import aggregate_grr
from core.uncertainty_para import choose
from utils.mse import error



domain_indirect = 7
domain_direct = 14
domain_sensitive = 2
dataset='Adults2'
Dataset = pd.read_csv('./scenarios/scenario3/'+dataset+'.csv', header=None)
column_sensitive = Dataset.iloc[:,0].copy()
column_direct = Dataset.iloc[:,1].copy()
column_indirect = Dataset.iloc[:,2].copy()
column_joint = Dataset.iloc[:,3].copy()
perturb_result = [] # store perturbation results of one run
num = len(column_direct) # number of clients
epsilon_list = [0.1, 0.2, 0.4, 0.8, 1, 1.2, 1.5]
domain_joint = domain_indirect * domain_direct
eps_mse = [] # store MSEs for different epsilon values
ave_error = []  # store MSEs from 100 perturbation runs for a fixed epsilon

print(f" Dataset: {dataset}")
print(f" Number of Users: {num:,}")
print(f" Attribute A Domain Size: {domain_direct}")
print(f" Attribute B Domain Size: {domain_indirect}")
print(f" Sensitive Attribute S Domain Size: {domain_sensitive}")
print(" " * 70)


############################## Real Frequency #############################
freq_real = real_frequency(column_joint, domain_joint,num) #Real frequency of attribute AB

############################## Compute Pr(A|S) ########################
cpt_array1 = conditional_probs(column_sensitive,column_direct,domain_sensitive,domain_direct)

############################## Compute Pr(B|A) ########################
cpt_array2 = conditional_probs(column_direct,column_indirect,domain_direct,domain_indirect)


for epsilon in epsilon_list:
    ave_error.clear()
    exp_eps = math.exp(epsilon)
    print("=" * 70)
    print(f" Privacy Budget: epsilon = {epsilon}")
    print("=" * 70)
    
    ######################## Inherent Uncertainty Selection #################
    print("============== Determine inherent uncertainty parameter ===============")
    max_values = np.nanmax(cpt_array1, axis=0)
    min_values = np.nanmin(cpt_array1, axis=0)
    index_list_SA = list(zip(max_values, min_values))
    index_list = []
    for i in range(domain_direct):
        alpha = index_list_SA[i][0]
        beta = index_list_SA[i][1]
        if beta == 0: # alpha / beta >= e^epsilon
            max_prob = np.max(cpt_array2[i, :])
            index_list.append([alpha*max_prob,beta*max_prob])
        elif alpha/beta >= math.exp(epsilon):
            max_prob = np.max(cpt_array2[i, :])
            index_list.append([alpha*max_prob,beta*max_prob])
        else:
            min_prob = np.min(cpt_array2[i, :])
            index_list.append([alpha*min_prob,beta*min_prob])
    alpha = -math.inf
    beta = math.inf
    for i in range (domain_direct):
        alpha_i = index_list[i][0]
        beta_i = index_list[i][1]
        result = choose(alpha_i,beta_i,alpha,beta,exp_eps)
        alpha = result[0]
        beta = result[1]
    print("(alpha,beta):",(alpha,beta))
    print(" " * 70)


    print("================= Recalibrate perturbation parameter =================")
    p,q = calibrate_parameters_grr(alpha,beta,exp_eps,domain_joint)
    #p = exp_eps / (exp_eps + domain_joint - 1)
    #q = (1 - p) / (domain_joint - 1)
    
    print(f" p = {p:.6f}")
    print(f" q = {q:.6f}")
    print(" " * 70)

    ########################### Client Perturb ##########################
    
    print("=========================== Client Perturb ===========================")
    print("Repeat 50 times")
    for _ in range(50):
        print(_)
        perturb_result.clear()
        for i in range(num) :
            value = column_joint.iloc[i]#value of a client
            value_updated = GRR(value,p,domain_joint)#perturb
            perturb_result.append(value_updated)#Simulate upload to the server
        # aggregate
        freq_est = aggregate_grr(perturb_result,domain_joint,num,p,q)

        # MSE
        mse = error(freq_est,freq_real)
        ave_error.append(mse)

    eps_mse.append(np.mean(ave_error))

for eps, mse in zip(epsilon_list, eps_mse):
    print(f"epsilon = {eps}: mse = {mse}")

'''
result_df = pd.DataFrame({
    'epsilon': epsilon_list,
    'MSE': eps_mse
})

result_df.to_csv('./scenarios/scenario3/eps_mse.csv', index=False)
'''
