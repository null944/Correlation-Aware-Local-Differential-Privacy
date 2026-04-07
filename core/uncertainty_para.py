from numba import njit
import math
import numpy as np
@njit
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

@njit(nopython=False)
def compute_index_list_numba(cpt_array, epsilon):
    tau = math.exp(epsilon)

    dS, dA = cpt_array.shape

    alpha = np.zeros((dS, dS))
    beta  = np.zeros((dS, dS))

    for a in range(dA):
        
        p = cpt_array[:, a]
        idx = np.argsort(p)
        p_sorted = p[idx]

        j = 0

        for i in range(dS):
            threshold = p_sorted[i] / tau
            while j < i and p_sorted[j] <= threshold and p_sorted[i] != 0:
                j += 1
            if j == 0:
                continue
            si = idx[i]
            
            for k in range(j):

                sj = idx[k]

                alpha[si, sj] += p_sorted[i]
                beta[si, sj]  += p_sorted[k]
    alpha_default = tau / (1 + tau)
    beta_default  = 1 / (1 + tau)

    final_alpha = -1e18 
    final_beta = 1e18   
    for i in range(dS):
        for j in range(dS):
            if i == j: continue
        
            a_k, b_k = alpha[i,j], beta[i,j]
            if a_k == 0 and b_k == 0:
                a_k = alpha_default
                b_k = beta_default
            final_alpha, final_beta = choose_numba(a_k, b_k, final_alpha, final_beta, tau)  
    return final_alpha, final_beta

def choose(alpha_k, beta_k, alpha, beta, exp_eps):
    if alpha_k >= alpha and beta_k <= beta:
        return alpha_k, beta_k
    if alpha_k <= alpha and beta_k >= beta:
        return alpha, beta
    if alpha_k > alpha and beta_k > beta:
        if (alpha_k - alpha) / (beta_k - beta) >= exp_eps:
            return alpha_k, beta_k
        else:
            return alpha, beta
    if alpha_k < alpha and beta_k < beta:
        if (alpha - alpha_k) / (beta - beta_k) < exp_eps:
            return alpha_k, beta_k
        else:
            return alpha, beta


def compute_uncertainty_parameter(cpt_array, exp_eps, d):
    """
    Determine inherent uncertainty parameters (alpha, beta) for GRR/AOUE.

    Parameters
    ----------
    cpt_array : np.ndarray
        Conditional probability table P(A | S), shape = (domain_sensitive, domain_target)
    exp_epsilon : float
        e^{epsilon}, privacy budget in exponential form.

    Returns
    -------
    alpha : float
        Upper bound of inherent uncertainty
    beta : float
        Lower bound of inherent uncertainty
    """

    max_values = np.nanmax(cpt_array, axis=0)
    min_values = np.nanmin(cpt_array, axis=0)
    index_list = list(zip(max_values, min_values))
    alpha = -math.inf
    beta = math.inf
    for i in range (d):
        alpha_i = index_list[i][0]
        beta_i = index_list[i][1]
        result = choose(alpha_i,beta_i,alpha,beta,exp_eps)
        alpha = result[0]
        beta = result[1]
    return alpha,beta