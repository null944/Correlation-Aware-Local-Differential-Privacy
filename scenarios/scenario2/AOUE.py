import sys
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
sys.path.append(ROOT)

import math
from utils.statistics import real_frequency,conditional_probs
import pandas as pd
import numpy as np
from core.perturbation import Encode,OUE,calibrate_parameters_oue
from core.aggregation import aggregate_oue
from core.uncertainty_para import compute_index_list_numba
from utils.mse import error


print("=" * 70)
print("                         AOUE Protocol (Scenario 2)")
print("=" * 70)
print(" " * 70)

############################## Dataset ################################
dataset = 'Adults'
Dataset = pd.read_csv('./scenarios/scenario2/'+dataset + '.csv', header=None)
column_sensitive = Dataset.iloc[:, 0]   # sensitive attribute S = S1×S2
column_direct = Dataset.iloc[:, 3]      # target attribute A
num = len(column_direct) # number of clients
domain_direct = 16 # domain size of A
domain_sensitive1 = 2 # domain size of S1
domain_sensitive2 = 5 # domain size of S2
domain_sensitive = domain_sensitive1 * domain_sensitive2 # domain size of S
catagory = [] # store all possible values of sensitive attributes
ave_error = [] # store MSEs from 100 perturbation runs for a fixed epsilon
perturb_result = [] # store perturbation results of one run

epsilon_list = [0.1, 0.2, 0.4, 0.8, 1, 1.2, 1.5]
eps_mse = [] # store MSEs for different epsilon values


print(f" Dataset: {dataset}")
print(f" Number of Users: {num:,}")
print(f" Attribute A Domain Size: {domain_direct}")
print(f" Sensitive Attribute S1 Domain Size: {domain_sensitive1}")
print(f" Sensitive Attribute S2 Domain Size: {domain_sensitive2}")
print(" " * 70)


############################## Real Frequency #############################
freq_real = real_frequency(column_direct, domain_direct,num) #Real frequency of attribute A

for a in range(domain_sensitive):
    catagory.append(a + 1)



############################## Joint Statistics ########################

'''
initialize the joint frequency table
row : sensitive attribute S
column : direct_corelated attribute A
'''

cpt_array = conditional_probs(column_sensitive,column_direct,domain_sensitive,domain_direct)


for epsilon in epsilon_list:
    ave_error.clear()
    exp_epsilon = math.exp(epsilon)
    print("=" * 70)
    print(f" Privacy Budget: epsilon = {epsilon}")
    print("=" * 70)
    
    ######################## Inherent Uncertainty Selection #################
    print("============== Determine inherent uncertainty parameter ===============")
    alpha,beta = compute_index_list_numba(cpt_array, epsilon)
    print("(alpha,beta):",(alpha,beta))
    print(" " * 70)
   

    print("================= Recalibrate perturbation parameter =================")
    p,q = calibrate_parameters_oue(alpha, beta, exp_epsilon)
    #p = 1/2
    #q = 1/(1+math.exp(epsilon))
    
    print('p:',p)
    print('q:',q)
    print(" " * 70)
    
    print("=========================== Client Perturb ===========================")
    print("Repeat 50 times")
    
    #############################Client Perturb#######################
    for j in range(50):#repeat 100 times
        print(j)
        perturb_result.clear()
        for i in range(num):#Simulate num clients
            value = column_direct.iloc[i]#value of a client
            en_value = Encode(value,domain_direct)#encode
            value_updated = OUE(en_value,p,q)#perturbrt
            perturb_result.append(value_updated)#Simulate upload to the server
        freq_est = aggregate_oue(perturb_result,domain_direct,num,p,q)# server aggregate and statistic
        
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

result_df.to_csv('./scenarios/scenario2/eps_mse.csv', index=False)
'''