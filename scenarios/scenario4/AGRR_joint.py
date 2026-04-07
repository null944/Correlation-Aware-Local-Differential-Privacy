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
print("                         AGRR Protocol (Scenario 4)")
print("=" * 70)
print(" " * 70)


dataset = 'diabetes_joint'
Dataset = pd.read_csv('./scenarios/scenario4/'+dataset + '.csv', header=None)
column_sensitive = Dataset.iloc[:, 0]   # sensitive attribute S = S1×S2
column_joint = Dataset.iloc[:, 3]      # target attribute A
perturb_result = [] # store perturbation results of one run
num = len(column_joint) # number of clients
domain_A = 2 # domain size of A
domain_B = 2 # domain size of B
domain_joint = domain_A * domain_B
domain_sensitive = 2 # domain size of S
epsilon_list = [0.1, 0.2, 0.4, 0.8, 1, 1.2, 1.5]
eps_mse = [] # store MSEs for different epsilon values
ave_error = []  # store MSEs from 100 perturbation runs for a fixed epsilon

print(f" Dataset: {dataset}")
print(f" Number of Users: {num:,}")
print(f" Attribute A Domain Size: {domain_A}")
print(f" Attribute B Domain Size: {domain_B}")
print(f" Sensitive Attribute S Domain Size: {domain_sensitive}")
print(" " * 70)



############################## Real Frequency #############################
freq_real = real_frequency(column_joint, domain_joint,num) #Real frequency of attribute A1A2

############################## Compute Pr(A|S1S2) ########################
cpt_array = conditional_probs(column_sensitive,column_joint,domain_sensitive,domain_joint)

for epsilon in epsilon_list:
    ave_error.clear()
    exp_eps = math.exp(epsilon)
    print("=" * 70)
    print(f" Privacy Budget: epsilon = {epsilon}")
    print("=" * 70)
    
    ######################## Inherent Uncertainty Selection #################
    print("============== Determine inherent uncertainty parameter ===============")
    alpha,beta = compute_uncertainty_parameter(cpt_array, exp_eps, domain_joint)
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

result_df.to_csv('./scenarios/scenario4/eps_mse.csv', index=False)
'''