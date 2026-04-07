import numpy as np
#aggregate
def aggregate_oue(perturb_result,domain,num,p,q):
    count = np.zeros(domain).astype(int)
    for value_updated in perturb_result:
        index_ones = np.where(value_updated==1)[0]
        for index in index_ones:
            count[index] = count[index] + 1
    count_est = (count - num*q) / (p - q)
    freq_est = count_est / np.sum(count_est)
    return freq_est


def aggregate_grr(perturb_result,d,num,p,q):
    count, _ = np.histogram(perturb_result, bins=d, range=(1, d + 1))
    count = count.astype(float)
    count_est = (count - num * q) / (p - q)
    freq_est = count_est / np.sum(count_est)
    return freq_est