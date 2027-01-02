# YunoSpring / math　

[日本語](#日本語) · [ORCID](https://orcid.org/0009-0008-8745-1395) · [X](https://x.com/migamiash) · [History](history.md)

## [Detecting primitive Hodge classes](https://doi.org/10.5281/zenodo.25895334)

**Preprint** · 2 January 2027 · Version 0.1.1 · [Zenodo](https://zenodo.org/records/25895334)

How can we recover a nonzero intersection number when an auxiliary class cancels it? This note gives a correction on a common support and checks 2,081 entries across 83 rows in four examples.

[English PDF](publications/detecting-primitive-hodge-classes/v0.1.1/note-en.pdf) · [Japanese PDF](publications/detecting-primitive-hodge-classes/v0.1.1/note-ja.pdf) · [SHA-256](publications/detecting-primitive-hodge-classes/v0.1.1/SHA256SUMS.txt)

## 006 · [Recovering 83 readings from 39](https://doi.org/10.5281/zenodo.25878353)

**Preprint** · 2 January 2027 · Version 0.1.1 · [Zenodo](https://zenodo.org/records/25878353)

How many of the original measurements must we keep? In four fixed tables, 39 readings recover all 83 using integer coefficients. A single exchange doubles the lattice index in three examples, but only one requires a larger multiplier to recover the input coordinates.

[English pp. 1–3](https://zenodo.org/records/25878353/files/note.pdf) · [Verification scripts and results](https://zenodo.org/records/25878353/files/verification.zip) · [SHA-256](https://zenodo.org/records/25878353/files/SHA256SUMS.txt)

## 005 · [Detecting a class in a finite table](https://doi.org/10.5281/zenodo.25868810)

**Preprint** · 1 January 2027 · Version 0.1.1 · [Zenodo](https://zenodo.org/records/25868810)

Three readings of one class are −4, 2 and 2. Their sum is zero. How many measurements distinguish all the remaining directions? This note gives explicit integral bases and primitive ranks for four products of elliptic curves, with reproducible exact calculations.

[English pp. 1–3](https://zenodo.org/records/25868810/files/note.pdf) · [Verification scripts and results](https://zenodo.org/records/25868810/files/verification.zip) · [SHA-256](https://zenodo.org/records/25868810/files/SHA256SUMS.txt)

## 004 · [Exact Delay in a Fixed Pencil on a Product of Projective Spaces](https://doi.org/10.5281/zenodo.25787297)

**Preprint** · 30 December 2026 · Version 1.0 · [Zenodo](https://zenodo.org/records/25787297)

How long can a lifting obstruction remain hidden in a fixed pencil? In this example, for each denominator exponent N ≥ 2, the congruence has a solution modulo $z^N$ but none modulo $z^{N+1}$. The paper gives explicit lifts and a formula for computing any row of the normalized transfer directly.

[English pp. 1–6](https://zenodo.org/records/25787297/files/paper.pdf) · [Verification scripts and results](https://zenodo.org/records/25787297/files/verification.zip) · [SHA-256](https://zenodo.org/records/25787297/files/SHA256SUMS.txt)

## 003 · [Degree Descent for Nodal Divisors Detecting a Primitive Hodge Class](https://doi.org/10.5281/zenodo.25755141)

**Preprint** · 29 December 2026 · Version 1.0 · [Zenodo](https://zenodo.org/records/25755141)

Suppose a primitive Hodge class restricts nontrivially to a nodal divisor. Can a divisor of lower degree detect the same class? Any nonzero section of lower positive degree that vanishes to order at least two at every node gives one. If a nodal divisor achieves the minimum positive degree among all detecting divisors, the note gives a lower bound on its number of nodes for degrees at least two.

[English pp. 1–2](https://zenodo.org/records/25755141/files/paper.pdf) · [Examples and citation](https://zenodo.org/records/25755141) · [Check the examples](https://zenodo.org/records/25755141/files/check.py)

Cite [10.5281/zenodo.25755141](https://doi.org/10.5281/zenodo.25755141) for 003. The paper and documentation are under CC BY 4.0, and the scripts are under MIT.

## 002 · [Delayed Detection by Polynomial Moments: A Local Problem Motivated by the Hodge Conjecture](https://doi.org/10.5281/zenodo.25753716)

**Preprint** · 29 December 2026 · Version 1.1 · [Zenodo](https://zenodo.org/records/25753716)

How many polynomial moments do we need to detect the strip between two graphs? Even when the graphs meet transversely at exactly two points in a fixed bidisc, no single degree bound works for every pair. If their difference polynomial has $s$ distinct complex roots, counting those outside the disc, some moment of total degree at most $s-2$ detects the strip.

This local question arose in research on the Hodge conjecture. The note neither proves nor disproves the conjecture.

[Signed PDF · English pp. 1–3](https://zenodo.org/records/25753716/files/paper.pdf) · [Files and citation](https://zenodo.org/records/25753716) · [Check the example in §3.2](https://zenodo.org/records/25753716/files/check.py)

Version 1.1 clarifies the connection to earlier work and adds a reference. The theorem, proof and worked example are unchanged. [Version 1.0](https://doi.org/10.5281/zenodo.25749927)

For 002 v1.1, cite [10.5281/zenodo.25753716](https://doi.org/10.5281/zenodo.25753716). The repository’s citation file applies to 001 only. The 002 manuscript and documentation are under CC BY 4.0, and the two scripts are under MIT.

## 001 · A Six-Row Determinant Built from Four Values

**Preprint** · 27 December 2026 · Version 1.0 · [Zenodo](https://doi.org/10.5281/zenodo.25684790)

Take four numbers. For each pair, write down its sum and product. Where do the differences come from?

Set $v_{ij}=(1,b_i+b_j,b_i b_j)$ and let $0$ denote a row of three zeros. The row order fixes the sign.

$$
\det\begin{pmatrix}
v_{12}&0\\
v_{34}&0\\
0&v_{13}\\
0&v_{24}\\
-v_{14}&-v_{14}\\
-v_{23}&-v_{23}
\end{pmatrix}
=-2\prod_{1\le i\lt j\le 4}(b_j-b_i).
$$

Each difference is a factor because the rows become dependent when two values coincide. The second proof explains the coefficient. Only two terms survive a Laplace expansion, and each contributes the negative of the Vandermonde product.

[Read the signed paper · English pp. 1–2, Japanese pp. 3–4](publications/001-six-row-determinant/six_rows.pdf) · [Identity](publications/001-six-row-determinant/X_EN01.png) · [Proof sketch](publications/001-six-row-determinant/X_EN02.png)

### Check every coefficient

From the repository root, run the [verification script](publications/001-six-row-determinant/verify_identity.py) with Python 3. It requires only the standard library.

```sh
python3 publications/001-six-row-determinant/verify_identity.py
```

On Windows, use `py -3` in place of `python3`. The script expands the determinant and the product separately over the integers. A successful run prints the following line.

```text
All coefficients agree. 24 nonzero monomials.
```

## 日本語

### [原始ホッジ類をどこまで検出できるか](https://doi.org/10.5281/zenodo.25895334)

補助的な類を加えると、元の交叉数が非零でも相殺されて零になることがあります。同じ台の上で元の値を取り戻す補正を示し、四例で83行・2,081成分を検算しました。

[日本語版 PDF](publications/detecting-primitive-hodge-classes/v0.1.1/note-ja.pdf) · [英語版 PDF](publications/detecting-primitive-hodge-classes/v0.1.1/note-en.pdf) · [SHA-256](publications/detecting-primitive-hodge-classes/v0.1.1/SHA256SUMS.txt)

### 006 · [四つの原始ホッジ格子における整数係数の復元](https://doi.org/10.5281/zenodo.25878353)

元の測定を何行残せば、すべての値を復元できるでしょうか。固定した四表では、計39行から全83行の測定値が整数係数で戻ります。同じ一行交換で格子指数が2倍になる三例のうち、座標の読出倍率も増えるのは一例です。

[日本語4〜6頁](https://zenodo.org/records/25878353/files/note.pdf#page=4) · [検算コードと結果](https://zenodo.org/records/25878353/files/verification.zip) · [SHA-256](https://zenodo.org/records/25878353/files/SHA256SUMS.txt)

### 005 · [有限の表で一つの類を検出する](https://doi.org/10.5281/zenodo.25868810)

同じ類の測定値は −4、2、2。足すと零になります。では、残るすべての方向を見分けるには何行必要でしょうか。楕円曲線の積の四例で、整数ホッジ類の基底と積偏極に対する原始部分の階数を、再現可能な計算とともに示します。

[日本語4〜6頁](https://zenodo.org/records/25868810/files/note.pdf#page=4) · [検算コードと結果](https://zenodo.org/records/25868810/files/verification.zip) · [SHA-256](https://zenodo.org/records/25868810/files/SHA256SUMS.txt)

### 004 · [射影空間の積上の固定ペンシルにおける持ち上げ障害の初出次数](https://doi.org/10.5281/zenodo.25787297)

ペンシルを固定したまま、持ち上げの障害はどこまで隠れるでしょうか。この例では、分母に許す指数を N ≥ 2 とすると、合同式は z の N 乗を法として解け、N+1 乗を法とすると初めて解けなくなります。持ち上げを具体的に構成し、正規化移送の任意の行を直接求める式を示します。

[日本語7〜12頁](https://zenodo.org/records/25787297/files/paper.pdf#page=7) · [検算コードと結果](https://zenodo.org/records/25787297/files/verification.zip) · [SHA-256](https://zenodo.org/records/25787297/files/SHA256SUMS.txt)

### 003 · [原始ホッジ類を検出する節点因子の次数降下](https://doi.org/10.5281/zenodo.25755141)

ある節点因子で検出できる原始ホッジ類を、より低い次数でも検出できるでしょうか。全節点で二次以上で消えるより低い正次数の非零切断があれば、その零因子が答えになります。検出するすべての因子の中で、次数2以上の節点因子が最小次数を達成するとき、その節点数の下限も導きます。

[日本語3〜4頁](https://zenodo.org/records/25755141/files/paper.pdf#page=3) · [検算・引用情報](https://zenodo.org/records/25755141) · [具体例の検算コード](https://zenodo.org/records/25755141/files/check.py)

003の引用には [10.5281/zenodo.25755141](https://doi.org/10.5281/zenodo.25755141) をお使いください。論文・文書はCC BY 4.0、スクリプトはMITです。

### 002 · [多項式モーメントによる検出の遅れ ― ホッジ予想に動機づけられた局所問題](https://doi.org/10.5281/zenodo.25753716)

二つのグラフに挟まれた帯を検出するには、何次までの多項式を試せばよいのでしょうか。固定した双円板の中で横断交点がちょうど二つでも、すべての組に共通する次数の上限はありません。一方、グラフの差を表す多項式が円板の外も含めて相異なる複素根を $s$ 個もつなら、総次数 $s-2$ 以下のどこかで検出できます。

ホッジ予想の研究から生まれた局所問題です。ホッジ予想の証明や反例を主張するものではありません。

[署名済みの論文・日本語は4〜6ページ](https://zenodo.org/records/25753716/files/paper.pdf#page=4) · [全7ファイルと引用情報](https://zenodo.org/records/25753716) · [第3.2節の具体例の検算](https://zenodo.org/records/25753716/files/check.py)

1.1版では先行研究との関係を明記し、文献を追加しました。定理・証明・具体例に変更はありません。[1.0版](https://doi.org/10.5281/zenodo.25749927)

002の1.1版の引用には [10.5281/zenodo.25753716](https://doi.org/10.5281/zenodo.25753716) をお使いください。リポジトリの引用ファイルは001専用です。002の論文・文書はCC BY 4.0、二つのスクリプトはMITです。

### 001 · 四つの値から作る六行の行列式

四つの数を二つずつ選び、和と積を並べると、行列式には六つの差が現れます。なぜ差が全部そろうのか。なぜ係数が −2 なのか。短いノートに二通りの証明を収めました。

標数が2でない体では、六行が独立になるのは四つの値がすべて異なるときに限ります。標数2では行列式は常に零です。

[署名済みの論文・日本語は3〜4ページ](publications/001-six-row-determinant/six_rows.pdf) · [公式の図](publications/001-six-row-determinant/X_JA01.png) · [証明の概略](publications/001-six-row-determinant/X_JA02.png) · [検算コード](publications/001-six-row-determinant/verify_identity.py)

上のコマンドで、左右を別々に展開し、整数係数をすべて比較できます。非零の単項式は24個です。確認したいのは数値例だけでなく、恒等式そのものです。

### Citation and files · 引用と原本

YunoSpring (2026). *A Six-Row Determinant Built from Four Values* (Version 1.0) [Preprint]. Zenodo. [https://doi.org/10.5281/zenodo.25684790](https://doi.org/10.5281/zenodo.25684790)

[All ten files](publications/001-six-row-determinant/) · [SHA-256 manifest](publications/001-six-row-determinant/SHA256SUMS.txt) · [Timestamp response](publications/001-six-row-determinant/SHA256SUMS.txt.tsr) · [Citation metadata](CITATION.cff)

The signed PDF, figures, code and verification files mirror the Zenodo release. The self-signed certificate identifies the signing key. For an independent comparison, use the [archived record](https://zenodo.org/records/25684790).

公開ファイルはZenodo掲載版と同一です。自己署名証明書は署名鍵の照合用です。照合の基準には上記の公開記録をご利用ください。

AI tools assisted with drafting, independent derivation and computational checks. No claim of priority is made.  
起草・独立した導出・計算の検査にAIを使用しました。優先性を主張しません。

[CC BY 4.0](LICENSE) · [License terms](https://creativecommons.org/licenses/by/4.0/)
