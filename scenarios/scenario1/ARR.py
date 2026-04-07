import sys
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
sys.path.append(ROOT)

import math
from utils.statistics import real_frequency,conditional_probs
import pandas as pd
import numpy as np
from core.perturbation import GRR
from core.perturbation import calibrate_parameters_grr
from core.uncertainty_para import compute_uncertainty_parameter
from core.aggregation import aggregate_grr
from utils.mse import error


print("=" * 70)
print("                               ARR Protocol")
print("=" * 70)
print(" " * 70)
d = 2
dataset = 'diabetes_rr'
Dataset = pd.read_csv('./scenarios/scenario1/'+ dataset+'.csv', header=None)
column_sensitive = Dataset.iloc[:,1].copy()#sensitive attribute S
column_direct = Dataset.iloc[:,0].copy()#corelated attribute A
num = len(column_direct)
perturb_result = []#Store the perturbed upload results for all users
domain_direct = 2
domain_sensitive = 2
epsilon_list = [0.1,0.2,0.4,0.8,1,1.2,1.5]
eps_mse = [] # store MSEs for different epsilon values
ave_error = []  # store MSEs from 100 perturbation runs for a fixed epsilon
perturb_result = []#Store the perturbed upload results for all users
print(f" Dataset: {dataset}")
print(f" Number of Users: {num:,}")
print(f" Attribute A Domain Size: {domain_direct}")
print(f" Sensitive Attribute S Domain Size: {domain_sensitive}")
print(" " * 70)



############################## Real Frequency #############################
freq_real = real_frequency(column_direct, domain_direct,num) #Real frequency of attribute A1/A2



############################## Compute Pr(A|S) ########################
cpt_array = conditional_probs(column_sensitive,column_direct,domain_sensitive,domain_direct)



for epsilon in epsilon_list:
    ave_error.clear()
    exp_eps = math.exp(epsilon)
    print("=" * 70)
    print(f" Privacy Budget: epsilon = {epsilon}")
    print("=" * 70)
    
    ######################## Inherent Uncertainty Selection #################
    print("============== Determine inherent uncertainty parameter ===============")
    alpha,beta = compute_uncertainty_parameter(cpt_array, exp_eps, domain_direct)
    print("(alpha,beta):",(alpha,beta))
    print(" " * 70)

   
    print("================= Recalibrate perturbation parameter =================")
    
    p,q = calibrate_parameters_grr(alpha,beta,exp_eps,domain_direct)
    #p = exp_eps / (exp_eps + domain_direct - 1)
    #q = (1 - p) / (domain_direct - 1)
    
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
            value = column_direct.iloc[i]#value of a client
            value_updated = GRR(value,p,domain_direct)#perturb
            perturb_result.append(value_updated)#Simulate upload to the server
        # aggregate
        freq_est = aggregate_grr(perturb_result,domain_direct,num,p,q)
        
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

result_df.to_csv('./scenarios/scenario4/eps_mse.csv', index=False)
'''

