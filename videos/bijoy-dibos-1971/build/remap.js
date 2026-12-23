// new (re-aligned voice) frame -> old (story) frame, piecewise linear through word starts
export const NF = [0, 137.0, 374.64, 493.08, 526.44, 575.02, 736.12, 762.03, 774.47, 872.38, 972.9, 1115.99, 1168.73, 1187.36, 1262.46, 1459.78, 1596.0, 1784.25, 1880.95, 2076.0, 2181.0, 2346.0, 2537, 2636];
export const OF = [0.0, 137.0, 451.0, 576.0, 623.0, 713.0, 889.0, 951.0, 986.0, 1086.0, 1161.0, 1226.0, 1263.0, 1280.0, 1327.0, 1461.0, 1596.0, 1786.0, 1881.0, 2076.0, 2181.0, 2346.0, 2537.0, 2636.0];
export const remap = (f) => { if (f <= NF[0]) return OF[0]; for (let i = 1; i < NF.length; i++) if (f <= NF[i]) { const t = (f - NF[i - 1]) / (NF[i] - NF[i - 1]); return OF[i - 1] + t * (OF[i] - OF[i - 1]); } return OF[OF.length - 1]; };
export const unmap = (g) => { if (g <= OF[0]) return NF[0]; for (let i = 1; i < OF.length; i++) if (g <= OF[i]) { const t = (g - OF[i - 1]) / (OF[i] - OF[i - 1]); return NF[i - 1] + t * (NF[i] - NF[i - 1]); } return NF[NF.length - 1]; };
