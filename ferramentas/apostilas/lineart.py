import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
def lineart(src, dst, size=700):
    im = Image.open(src).convert('RGBA'); im.thumbnail((size, size), Image.LANCZOS)
    a = np.asarray(im).astype(float) / 255
    al = a[..., 3]; L = (a[..., :3] @ [.299, .587, .114])
    L = nd.gaussian_filter(L, 2.2)
    q = np.round(L * 5) / 5  # posterize -> face boundaries
    q = nd.median_filter(q, 9)
    e = (np.hypot(nd.sobel(q, 0), nd.sobel(q, 1)) > .5)
    m = al > .5
    edge_a = m ^ nd.binary_erosion(m, iterations=3)
    e = (e & nd.binary_erosion(m, iterations=4))
    lab, n = nd.label(e); sz = nd.sum(e, lab, range(1, n + 1))
    e = np.isin(lab, 1 + np.where(sz > 120)[0])
    e = nd.binary_dilation(e, iterations=1) | edge_a
    out = np.zeros(al.shape + (4,), np.uint8); out[..., 3] = (m * 255).astype(np.uint8); out[..., :3] = 255
    out[e] = [36, 50, 63, 255]
    Image.fromarray(out).save(dst)
if __name__ == '__main__':
    lineart(sys.argv[1], sys.argv[2])
