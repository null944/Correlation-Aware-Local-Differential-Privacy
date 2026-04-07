import numpy as np
import math
import time
from numba import njit

#domain_collec_list = [100,200,300,400,500,600,700,800,900,1000]
#domain_sens_list = [100,500,1000,3000,6000,10000]
domain_collec_list = [200]
domain_sens_list = [5000]
epsilon = 1
exp_epsilon = math.exp(epsilon)
repeat_times = 3
server_time1 = np.zeros(repeat_times)
server_time2 = np.zeros(repeat_times)
server_time3 = np.zeros(repeat_times)

ave_time1 = []
ave_time2 = []
ave_time3 = []


def generate_random_cpt(domain_sensitive, domain_collected):

    conditional_prob = np.zeros((domain_sensitive, domain_collected))

    for i in range(domain_sensitive):
        random_numbers = np.random.rand(domain_collected)
        conditional_prob[i] = random_numbers / np.sum(random_numbers)

    return conditional_prob


#@njit
def choose_numba(alpha_k,beta_k,alpha,beta,exp_epsilon):

    if alpha_k >= alpha and beta_k <= beta:
        return alpha_k,beta_k

    if alpha_k <= alpha and beta_k >= beta:
        return alpha,beta

    if alpha_k > alpha and beta_k > beta:

        delta1 = alpha_k - alpha
        delta2 = beta_k - beta

        if delta1/delta2 >= exp_epsilon:
            return alpha_k,beta_k
        else:
            return alpha,beta

    if alpha_k < alpha and beta_k < beta:

        delta1 = alpha - alpha_k
        delta2 = beta - beta_k

        if delta1/delta2 <= exp_epsilon:
            return alpha_k,beta_k
        else:
            return alpha,beta

    return alpha,beta


#@njit(nopython=False)
def compute_index_list_numba(cpt_array, epsilon):
    sort_time = 0
    time_comp = 0
    time_write = 0
    tau = math.exp(epsilon)

    dS, dA = cpt_array.shape

    alpha = np.zeros((dS, dS))
    beta  = np.zeros((dS, dS))

    for a in range(dA):
        time1 = time.perf_counter()
        p = cpt_array[:, a]
        idx = np.argsort(p)
        p_sorted = p[idx]
        time2 = time.perf_counter()
        sort_time = sort_time + (time2 - time1)
        j = 0

        for i in range(dS):
            time3 = time.perf_counter()
            threshold = p_sorted[i] / tau
            while j < i and p_sorted[j] <= threshold and p_sorted[i] != 0:
                j += 1
            time4 = time.perf_counter()
            time_comp = time_comp + (time4 - time3)
            if j == 0:
                continue
            time5 = time.perf_counter()
            si = idx[i]
            
            for k in range(j):

                sj = idx[k]

                alpha[si, sj] += p_sorted[i]
                beta[si, sj]  += p_sorted[k]
            time6 = time.perf_counter()
            time_write = time_write + (time6 - time5)
    alpha_default = tau / (1 + tau)
    beta_default  = 1 / (1 + tau)
    '''
    for i in range(dS):
        for j in range(dS):
            if alpha[i,j] == 0 and beta[i,j] == 0:
                alpha[i,j] = alpha_default
                beta[i,j]  = beta_default
    '''
    print("sort_time:",sort_time)
    print("compare_time:",time_comp)
    print("write_time:",time_write)
    final_alpha = -1e18 
    final_beta = 1e18   
    time7 = time.perf_counter()
    for i in range(dS):
        for j in range(dS):
            if i == j: continue
            
            a_k, b_k = alpha[i,j], beta[i,j]
            if a_k == 0 and b_k == 0:
                a_k = alpha_default
                b_k = beta_default
            final_alpha, final_beta = choose_numba(a_k, b_k, final_alpha, final_beta, exp_epsilon)
    time8 = time.perf_counter()   
    print("choose_time:",time8 - time7)     
    return final_alpha, final_beta
   
    '''
    size = dS * (dS - 1)

    index_list = np.zeros((size,2))

    t = 0

    for i in range(dS):
        for j in range(dS):
            if i != j:
                index_list[t,0] = alpha[i,j]
                index_list[t,1] = beta[i,j]
                t += 1

    return index_list
    '''
    


domain_collected = domain_collec_list[0]

for domain_collected in domain_collec_list:
    ave_time1.clear()
    ave_time2.clear()
    ave_time3.clear()
    for domain_sensitive in domain_sens_list:
        for a in range(repeat_times):
            cpt = generate_random_cpt(domain_sensitive, domain_collected)
            start = time.perf_counter()
            cpt_array = np.array(cpt)
            '''
            alpha_mat,beta_mat = compute_index_list_numba(cpt_array, epsilon,exp_epsilon)
            alpha = -math.inf
            beta = math.inf
            for i in range(domain_sensitive):
                for j in range(domain_sensitive):
                    if i == j:
                        continue
                    alpha_k = alpha_mat[i, j]
                    beta_k  = beta_mat[i, j]
            
                    alpha, beta = choose_numba(alpha_k, beta_k, alpha, beta,exp_epsilon)
            '''
            alpha,beta = compute_index_list_numba(cpt_array, epsilon)
            '''
            print("alpha:",alpha)
            print("beta:",beta)
            s_indices = np.arange(domain_sensitive)
            s_i_indices, s_j_indices = [], []#store all possible (s_i,s_j)pairs
            #compute all possible (s_i,s_j)pairs
            for s_i in range(1,domain_sensitive+1):
                for s_j in range(1,domain_sensitive+1):
                    if s_j != s_i:
                        s_i_indices.append(s_i-1)
                        s_j_indices.append(s_j-1)
            s_i_indices = np.array(s_i_indices)
            s_j_indices = np.array(s_j_indices)
            #extract the corresponding row in cpt
            p_i_matrix = cpt_array[s_i_indices]  # shape: (len(s_i_indice), domain_collected)
            p_j_matrix = cpt_array[s_j_indices]  # shape: (len(s_j_indice), domain_collected)
            #Parallel computation of all ratios corresponding to pairs (s_i, s_j)
            with np.errstate(divide='ignore', invalid='ignore'):

                ratios = np.divide(
                    p_i_matrix,
                    p_j_matrix,
                    out=np.zeros_like(p_i_matrix),  
                    where=(p_j_matrix != 0)          
                )

                inf_mask = (p_i_matrix > 0) & (p_j_matrix == 0)
                ratios[inf_mask] = np.inf
            condition = ratios >= exp_epsilon  # p_i/p_j >= exp(epsilon)
            alpha_i_values = np.sum(p_i_matrix * condition, axis=1) # store all alternative alpha_i
            beta_i_values = np.sum(p_j_matrix * condition, axis=1) # store all alternative beta_i
            empty_mask = ~np.any(condition, axis=1)
            alpha_default = exp_epsilon / (1 + exp_epsilon)
            beta_default  = 1 / (1 + exp_epsilon)

            alpha_i_values[empty_mask] = alpha_default
            beta_i_values[empty_mask]  = beta_default

            index_list = [[alpha, beta] for alpha, beta in zip(alpha_i_values, beta_i_values)]
            alpha = -math.inf
            beta = math.inf
            for list in index_list:
                alpha_k = list[0]
                beta_k = list[1]
                result = choose_numba(alpha_k,beta_k,alpha,beta,exp_epsilon)
                alpha = result[0]
                beta = result[1]
            print("alpha:",alpha)
            print("beta:",beta)
            '''
            middle = time.perf_counter()

            p = 1/2
            q = (alpha - beta*exp_epsilon) / ((exp_epsilon-1)+2*(alpha - beta*exp_epsilon))

            end = time.perf_counter()

            server_time1[a] = middle - start
            server_time2[a] = end - middle
            server_time3[a] = server_time1[a] + server_time2[a]

        ave_time1.append(np.mean(server_time1))
        ave_time2.append(np.mean(server_time2))
        ave_time3.append(np.mean(server_time3))


    with open("./eval/results/time_cost_S2_AOUE_server.txt", "a") as f:

        f.write("\n" + "="*50 + "\n")
        f.write("clock:" + time.strftime("%Y-%m-%d %H:%M:%S") + "\n")
        f.write("domain_collected fixed: " + str(domain_collected) + "\n")
        f.write("domain_sensitive: " + str(domain_sens_list) + "\n")
        f.write("uncertainty_time= " + str(ave_time1) + "\n")
        f.write("pertubation_time= " + str(ave_time2) + "\n")
        f.write("total_time=" + str(ave_time3) + "\n")