# Stein–Shakarchi《泛函分析》第 5–8 章习题复核记录

按 2011 年版 *Functional Analysis: Introduction to Further Topics in Analysis* 的印刷页，逐题核对 Exercises、Problems、题内分问及提示所用的条件。后四章共有 124 道题，旧稿没有遗漏整道题。本轮修改了 43 个题号下的解答，改动包括纠正结论、补全证明、校正原书提示，以及说明已有证明的适用范围。篇末逐题列出印刷页和修订版解答页。

| 章 | 印刷页 | Exercises | Problems | 其中整题带星号 | 本轮改动题数 |
| --- | --- | ---: | ---: | ---: | ---: |
| 5　概率论基础 | 227–237 | 35 | 5 | 2 | 11 |
| 6　布朗运动 | 268–275 | 21 | 7 | 4 | 11 |
| 7　多复变函数 | 314–320 | 19 | 6 | 6 | 7 |
| 8　傅里叶分析中的振荡积分 | 398–408 | 23 | 8 | 8 | 14 |
| **合计** | | **98** | **26** | **20** | **43** |

## 第 5 章　概率论基础

- **E22（印刷页 232）**　平稳序列可以表示成移位轨道，但序列空间应赋予该过程的联合分布。如果把原题对定理 2.1 的引用理解为沿用各边缘分布的乘积测度，结论就不成立。取一个对称随机符号 $Z$，令所有 $f_n=Z$。若该过程由独立符号的乘积移位表示，事件 $g_0=1$ 将是概率为 $1/2$ 的不变事件，与遍历性矛盾。修订稿在正确的路径测度下给出表示及遍历平均的极限。
- **E23、E26(b)、E31(d)**　E23 的反命题排除有限极限。对非负、均值无穷的独立同分布变量，截断后用强大数律可证明平均值趋于正无穷。E26(b) 在任意概率空间上给出一致有界鞅的终值表示，覆盖 $1<p\le\infty$。E31(d) 保留反例，并补出从开立方体判据推出弱收敛的证明，解释弱收敛为何不能保证任意开集上的质量收敛。
- **P4**　对有限方差独立同分布变量的重对数律，修订稿交代了如何对独立随机区间条件化，再用布朗运动的强 Markov 性证明相继停止的路径段独立同分布。
- **E7、E12、E13、E16、E19、E21**　分别补明了独立性的归纳步骤、半开网格的积分逼近、商空间的维数论证、Walsh 部分和与条件期望的对应、零函数时的等号，以及进制展开的首位下标。原书第 232 页应从 $j=1$ 起统计前 $N$ 位。

## 第 6 章　布朗运动

- **E9(c)（印刷页 270）**　旧解把“两条路径像含有同一个 Wiener 满测度 Borel 集”写成了必要条件。设两条路径像为 $A,B$。在原始坐标迹 $\sigma$-代数或其自身完备化下，正确的充要条件是 $A\mathbin{\triangle}B$ 包含在某个 Wiener 零测 Borel 集中。保持所有时间坐标的对应必须把路径映到自身，删去这个零集即可构造对应。如果允许另加环境概率空间的零集，两种完备化可以不同，判据不再适用。修订稿分别给出反例。
- **E18(c)（印刷页 272）**　按本书对布朗滤过的增广约定，停止时刻的 $\sigma$-代数由停止路径的坐标与全空间的零集共同生成。取 $\sigma=0$，停止路径恒为零，但 $\mathcal A_0$ 仍含非空的 Wiener 零集。这个例子说明了为什么仅取停止路径所生成的平凡 $\sigma$-代数再作自身完备化不够。修订稿也处理了 $\sigma=\infty$ 的情形。
- **P4、P6、P7**　P4 在同一概率一事件上处理所有实数水平或所有平面开圆盘。P6 对每个足够小的半径都在相应球面上找到了破坏边值收敛的内点。P7 给出具体的 Lebesgue 刺。取原题的截面平方半径 $f(s)=e^{-2/s}$，在每个二进轴向区间 $[a,2a]$ 上把命中概率控制为 $O(a)$。求和得到尖端不正则，所有 $d\ge3$ 都适用。
- **E3、E5、E10、E11、E13、P3**　E3 指出原提示的函数起点不在规定的路径空间。E5 补零范数。E10 由有限和得到无穷级数的矩估计。E11 在协方差为 $I_d$ 时算出 $\mathbb E\lvert S_n\rvert^2/n=d$。E13 校正高斯独立性的交叉引用。P3 写出构造布朗运动时用到的 Parseval 恒等式。

## 第 7 章　多复变函数

- **E5(b)、E8（印刷页 315–316）**　E5(b) 的提示把对数型函数放在方程右端，这样选取右端反而存在 $C^1$ 解。修订稿算出其原函数，再把 $z(\log(1/\lvert z\rvert))^\eta$ 用作所求的非 Lipschitz 解，取它的 $\bar\partial$ 导数作连续右端。E8(a) 中以 $\rho$ 作边界坐标要求 $d\rho\ne0$。对半空间取 $\rho=x_d^3$、$F=x_d$，二者都消失在边界上，但 $F/\rho=x_d^{-2}$ 不能连续延拓。正则条件下则有 $F=\rho G$ 及原题要求的 $C^{k-1}$ 正则性。
- **P5（印刷页 320）**　全纯域的边界条件要按“在每一个边界点都不能局部延拓”理解。若仅要求每个边界点都有某个足够大的球，使延拓到整个球失败，非拟凸球壳也可满足这个较弱条件。修订稿给出反例，并在标准的局部定义下证明原结论。
- **E15、P3、P4、P6**　补出混合符号超曲面各点的 Levi 形式、$C^1$ 的 CR 边值所需的分布等式，以及闭包上的光滑可解性与正规解的适用条件。Lewy 方程的相对基本解重新核对了左不变算子、群卷积的相位和边界分布极限。涉及深层定理的地方写明引用及其用途。[Kohn 定理的闭包光滑版本，Shaw 文中第 110 页](https://doi.org/10.1090/conm/646/12944) · [Greiner–Kohn–Stein 的 Lewy 方程定理](https://doi.org/10.1073/pnas.72.9.3287)

## 第 8 章　傅里叶分析中的振荡积分

- **E18(c)（印刷页 403）**　原题形式反演里的算子次序有实质影响。在奇数维 $d\ge3$，对正高斯函数先作 $\mathcal R_B^*\mathcal R_B f$，所得积分在每一点发散。先对内层变换作末坐标的 $d-1$ 阶微分，则对任意 Schwartz 函数有逐点的绝对收敛反演公式
  $$
  \mathcal R_B^*(i\partial_d)^{d-1}\mathcal R_B f
   =\frac{(2\pi)^{d-1}}{\lvert\det C\rvert}\,f,
  \qquad B(x',y')=(Cx')\cdot y'.
  $$
  绝对收敛由 $\eta=\tau Cx'$ 的变量代换和 $\widehat f\in L^1$ 得到。对一般 $L^2$ 数据，另用极化给出有界延拓的意义。
- **E20（印刷页 403–404）**　原题所要求的改善型三角形内估计成立。若进一步问第 7 节带紧支撑振幅的局部算子的完整指数范围，则 $L^\infty\to L^1$ 也成立。在振幅于某个关联点非零、旋转曲率非零时，完整 Riesz 图在 $(1/p,1/q)$ 坐标中是四边形，顶点为 $(0,0),(d/(d+1),1/(d+1)),(1,1),(0,1)$。用小球测试及其对偶排除其余指数。
- **P4（印刷页 406–407）**　平面弯曲弧的限制定理成立。提示中的 $p$ 是延拓估计的输入指数，$F\,d\mu*F\,d\mu$ 的密度属于满足 $3/r=1+2/p$ 的 $L^r$，范围为 $1\le p<4$。短抛物线弧给出直接检验。平方可积性会要求 $\int_{s<t}(t-s)^{-1}\,ds\,dt<\infty$，而该积分发散。这同时否定印本在 $p=2$ 处写的 $L^p$ 和中间一步包含的 $p=4$。另用局部帽和单驻点锥验证限制估计的指数范围最优。
- **E3、E5、E8、E11、E14、E16、P2、P3**　补出完整的驻相相位与双侧频率下界、图像上的表面测度、任意维的 Knapp 必要条件，以及非齐次 Schrödinger 方程中正确的时间增量和逼近方式。P2 说明了几乎处处的中心可以同时控制所有球面半径。P3 为粗糙初值明确构造逐点恢复初速度所用的波解代表。
- **P6、P7、P8**　分别核对圆问题的 Hardy 下界、双曲线振荡积分在 $\lambda=0$ 的发散，以及 Voronoï 级数的整数端点和均方主项。按书中闭端点约定，正整数 $m$ 处的级数和等于 $\Delta(m)-d(m)/2$。普通逐点收敛所用的算术定理与平滑 Poisson 求和的步骤分别给出。[Ivić，第三章 Voronoï 求和公式](https://bibliotheque.imo.universite-paris-saclay.fr/media/filer_public/86/6d/866d1cf0-a942-4f8a-9d30-7cb3b03e1b1c/i_ivic-66.pdf)

## 124 道题索引

E 表示 Exercise，P 表示 Problem，星号沿用原书。索引中的“原解通过”也包括旧版已有的正确勘误。“本轮修订”包括证明细节和记号的改动。解答页是每道题在本次英文 PDF 中的起始页。

### 第 5 章

| 题号 | 主题（英文解答书签） | 印刷页 | 解答页 | 核对结果 |
| --- | --- | ---: | ---: | --- |
| E1 | Odd numbers of coin tosses | 227 | 47 | 原解通过 |
| E2 | Pairwise independence without joint independence | 227 | 47 | 原解通过 |
| E3 | Maximality of the Rademacher sequence | 227 | 47 | 原解通过 |
| E4 | Uniqueness on an intersection class | 227 | 47 | 原解通过 |
| E5 | Independence and product laws | 228 | 47 | 原解通过 |
| E6 | A coordinate realization of independent variables | 228 | 48 | 原解通过 |
| E7 | Joining independent sigma-algebras | 228 | 48 | 本轮修订 |
| E8 | Linear images and Gaussian sums | 228 | 48 | 原解通过 |
| E9 | Orthogonality in an isotropic Gaussian subspace | 228 | 48 | 原解通过 |
| E10 | Almost sure convergence and convergence in law | 229 | 48 | 原解通过 |
| E11 | A standard Gaussian on the unit interval | 229 | 49 | 原解通过 |
| E12 | Integration against a distribution measure | 229 | 49 | 本轮修订 |
| E13 | Infinite codimension of the Rademacher span | 229 | 49 | 本轮修订 |
| E14 | A natural boundary for a random power series | 229 | 49 | 原解通过 |
| E15 | Dyadic expectations on the Rademacher span | 230 | 49 | 原解通过 |
| E16 | The Walsh-Paley basis and its characters | 230 | 50 | 本轮修订 |
| E17 | Exponential square integrability of sign sums | 230 | 50 | 原解通过 |
| E18 | Failure of Hausdorff-Young above two | 231 | 50 | 原解通过 |
| E19 | Comparing moments of sign sums | 231 | 50 | 本轮修订 |
| E20 | The two Borel-Cantelli estimates | 231 | 50 | 原解通过 |
| E21 | Digit frequencies in integer bases | 231 | 51 | 本轮修订 |
| E22 | Stationarity as invariance of the path law | 232 | 51 | 本轮修订 |
| E23 | Necessity of a finite first moment | 232 | 51 | 本轮修订 |
| E24 | Two conditional expectations | 232 | 51 | 原解通过 |
| E25 | Square-integrable closed martingales | 232 | 52 | 原解通过 |
| E26 | Terminal variables for bounded martingales | 233 | 52 | 本轮修订 |
| E27 | The limit of increasing conditional expectations | 233 | 52 | 原解通过 |
| E28 | Doob's maximal inequality and the terminal level set | 233 | 52 | 原解通过 |
| E29 | Vector-valued martingale maxima | 233 | 53 | 原解通过 |
| E30 | Dyadic averages and the Hardy-Littlewood maximal function | 234 | 53 | 原解通过 |
| E31 | Weak convergence and boundary mass | 234 | 53 | 本轮修订 |
| E32 | Fourier transform of an anisotropic Gaussian | 234 | 54 | 原解通过 |
| E33 | The scaling limit of the nearest-neighbor walk | 235 | 54 | 原解通过 |
| E34 | Repeated visits to every lattice point | 235 | 54 | 原解通过 |
| E35 | Escape from bounded sets in transient dimensions | 235 | 55 | 原解通过 |
| P1 | The distribution function of biased binary digits | 235 | 56 | 原解通过 |
| P2\* | Lacunary Fourier series on the circle | 236 | 56 | 原解通过 |
| P3 | The Lindeberg central limit theorem | 236 | 57 | 原解通过 |
| P4\* | The law of the iterated logarithm | 236 | 57 | 本轮修订 |
| P5 | Isotropic random flights | 237 | 58 | 原解通过 |

### 第 6 章

| 题号 | 主题（英文解答书签） | 印刷页 | 解答页 | 核对结果 |
| --- | --- | ---: | ---: | --- |
| E1 | Gaussian limits and the normalization of the walk | 268 | 59 | 原解通过 |
| E2 | Completeness and separability of path space | 269 | 59 | 原解通过 |
| E3 | Path space is not sigma-compact | 269 | 59 | 本轮修订 |
| E4 | A compact metric space and its continuous functions are separable | 269 | 59 | 原解通过 |
| E5 | Norm-preserving continuous extension | 269 | 59 | 本轮修订 |
| E6 | A common modulus of continuity on compact path families | 269 | 60 | 原解通过 |
| E7 | Weak limits on open and continuity sets | 269 | 60 | 原解通过 |
| E8 | The path law of any Brownian realization | 270 | 60 | 原解通过 |
| E9 | Strict realizations and pathwise isomorphism | 270 | 60 | 本轮修订 |
| E10 | Khinchin bounds for bounded independent increments | 270 | 61 | 本轮修订 |
| E11 | A maximal central limit bound with every polynomial tail | 270 | 61 | 本轮修订 |
| E12 | Growth at large times | 271 | 61 | 原解通过 |
| E13 | Time inversion | 271 | 62 | 本轮修订 |
| E14 | Unbounded normalized oscillation at zero and infinity | 271 | 62 | 原解通过 |
| E15 | Finite-dimensional Gaussian densities | 272 | 62 | 原解通过 |
| E16 | Right continuity of the Brownian filtration | 272 | 62 | 原解通过 |
| E17 | Left continuity at positive times | 272 | 62 | 原解通过 |
| E18 | The sigma-algebra at a stopping time | 272 | 63 | 本轮修订 |
| E19 | Sphere and ball mean values | 272 | 63 | 原解通过 |
| E20 | Lipschitz graphs and the exterior cone | 272 | 63 | 原解通过 |
| E21 | Composition of harmonic measures | 273 | 64 | 原解通过 |
| P1 | A continuous modification from moment estimates | 273 | 65 | 原解通过 |
| P2 | Donsker's invariance principle | 273 | 65 | 原解通过 |
| P3 | A Hilbert-space construction of Brownian motion | 274 | 65 | 本轮修订 |
| P4\* | Hitting points, recurrence, and transience | 274 | 66 | 本轮修订 |
| P5\* | The law of the iterated logarithm for Brownian motion | 275 | 66 | 原解通过 |
| P6\* | Boundary regularity detected by continuous exit data | 275 | 67 | 本轮修订 |
| P7\* | Lebesgue's thorn and an irregular boundary point | 275 | 67 | 本轮修订 |

### 第 7 章

| 题号 | 主题（英文解答书签） | 印刷页 | 解答页 | 核对结果 |
| --- | --- | ---: | ---: | --- |
| E1 | Uniqueness on a polydisc | 314 | 68 | 原解通过 |
| E2 | Logarithmic convexity of the radii | 314 | 68 | 原解通过 |
| E3 | A planar domain with a prescribed natural boundary | 315 | 68 | 原解通过 |
| E4 | A zero set cannot be compact in the domain | 315 | 68 | 原解通过 |
| E5 | Modulus of continuity of the Cauchy transform | 315 | 69 | 本轮修订 |
| E6 | The Cauchy-Pompeiu formula | 315 | 69 | 原解通过 |
| E7 | Compact support and holomorphic moments | 315 | 69 | 原解通过 |
| E8 | Dividing by a defining function | 316 | 70 | 本轮修订 |
| E9 | Uniqueness of the Dirichlet extension | 316 | 70 | 原解通过 |
| E10 | Failures on a spherical shell | 316 | 70 | 原解通过 |
| E11 | Connectivity of the complement and the collars | 316 | 70 | 原解通过 |
| E12 | Moment characterization of planar boundary traces | 316 | 71 | 原解通过 |
| E13 | Removing the mixed quadratic terms in a boundary graph | 317 | 71 | 原解通过 |
| E14 | Flattening a planar curve to finite order | 317 | 72 | 原解通过 |
| E15 | Entire continuation from a mixed-sign quadric | 317 | 72 | 本轮修订 |
| E16 | Failure of the local maximum principle in one variable | 317 | 72 | 原解通过 |
| E17 | Cayley coordinates and Heisenberg transformations | 317 | 72 | 原解通过 |
| E18 | Gaussian holomorphic spaces and their projections | 318 | 73 | 原解通过 |
| E19 | The Hardy space and the boundary Cauchy projection | 318 | 73 | 原解通过 |
| P1\* | Hartogs' theorem on separate holomorphy | 319 | 74 | 原解通过 |
| P2\* | Weierstrass preparation from the argument principle | 319 | 74 | 原解通过 |
| P3\* | Bochner-Martinelli extension of continuously differentiable CR data | 319 | 75 | 本轮修订 |
| P4\* | Smooth solvability and the normal solution | 319 | 75 | 本轮修订 |
| P5\* | The Levi problem and a single nonextendible function | 320 | 76 | 本轮修订 |
| P6\* | An explicit relative inverse for the Lewy operator | 320 | 76 | 本轮修订 |

### 第 8 章

| 题号 | 主题（英文解答书签） | 印刷页 | 解答页 | 核对结果 |
| --- | --- | ---: | ---: | --- |
| E1 | The Fourier transform of surface measure on the sphere | 398 | 78 | 原解通过 |
| E2 | An obstruction from a flat patch | 398 | 78 | 原解通过 |
| E3 | One-dimensional stationary phase to arbitrary order | 398 | 78 | 本轮修订 |
| E4 | The higher derivative van der Corput bound | 398 | 79 | 原解通过 |
| E5 | Fourier decay of a finite-type monomial curve | 399 | 79 | 本轮修订 |
| E6 | Three necessary inequalities for spherical averages | 399 | 79 | 原解通过 |
| E7 | Sharpness of the Sobolev gain at the Hilbert exponent | 399 | 79 | 原解通过 |
| E8 | Three descriptions of surface measure | 399 | 80 | 本轮修订 |
| E9 | Principal curvature under rigid motions and dilation | 400 | 80 | 原解通过 |
| E10 | The endpoint radial obstruction to restriction | 400 | 81 | 原解通过 |
| E11 | The cap test for Fourier restriction | 400 | 81 | 本轮修订 |
| E12 | The chirp factorization of the free Schrödinger group | 401 | 81 | 原解通过 |
| E13 | Existence and decay of the Airy integral | 401 | 82 | 原解通过 |
| E14 | Time continuity of the Duhamel integral | 401 | 82 | 本轮修订 |
| E15 | Mass and the corrected nonlinear energy | 401 | 82 | 原解通过 |
| E16 | Uniqueness of the distributional inhomogeneous evolution | 402 | 82 | 本轮修订 |
| E17 | Uniqueness and stability at the mass-critical power | 402 | 83 | 原解通过 |
| E18 | The bilinear Radon transform and its normalization | 402 | 83 | 本轮修订 |
| E19 | Localization and the exact Sobolev gain | 403 | 84 | 原解通过 |
| E20 | Improving estimates under rotational curvature | 403 | 84 | 本轮修订 |
| E21 | Thickening a convex body | 404 | 85 | 原解通过 |
| E22 | Two weighted divisor sums | 405 | 85 | 原解通过 |
| E23 | Integrating the Bessel recurrence | 405 | 85 | 原解通过 |
| P1\* | The Jacobian of the Gauss map | 405 | 86 | 原解通过 |
| P2\* | Spherical maximal estimates and differentiation | 406 | 86 | 本轮修订 |
| P3\* | Initial-velocity recovery for the wave equation | 406 | 87 | 本轮修订 |
| P4\* | Sharp planar restriction on a curved arc | 406 | 88 | 本轮修订 |
| P5\* | A spacetime estimate for the wave propagator | 407 | 88 | 原解通过 |
| P6\* | Hardy's series and the circle discrepancy | 407 | 89 | 本轮修订 |
| P7\* | Two integral representations and the factor of two | 407 | 89 | 本轮修订 |
| P8\* | Voronoï's exact identity for the divisor discrepancy | 408 | 90 | 本轮修订 |

本次 PDF 共 92 页。前四章另有 143 道习题的复核记录。两轮合计核对 267 道，覆盖全书 207 道 Exercises 与 60 道 Problems。
