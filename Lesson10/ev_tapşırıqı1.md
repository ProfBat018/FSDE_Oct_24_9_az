# Ev tapşırıqı

SVD və PCA alqoritmlərini araşdırmaq. Dərsdəki formullar ilə balaca bir matrisin \(S\), \(U\), \(T\) matrislərini çıxarmaq.

## Nəzarətsiz öyrənmədə SVD

Sinqulyar qiymət ayrılışı (SVD) verilənlər matrisini üç matrisin hasilinə ayırır. Nəzarətsiz öyrənmədə bu ayrılış ölçü azaldılması və əsas komponentlər analizi (PCA) üçün istifadə olunur: ən böyük sinqulyar qiymət ən çox informasiya daşıyan istiqamətə uyğun gəlir.

## Verilmiş matris

#### nümunə matris 
\[
A = \begin{pmatrix} 2 & 2 \\ -1 & 1 \end{pmatrix}
\]

#### sizin tapşırıq üçün matris 
\[
B = \begin{pmatrix} 3 & 3 \\ -2 & 2 \end{pmatrix}
\]


**Tapşırıq.** \(A\) matrisini

\[
A = U\, S\, T
\]

şəklində yazın.

- \(U\) — sol sinqulyar vektorlardan düzələn ortonormal matris
- \(S\) — sinqulyar qiymətlərdən düzələn diaqonal matris
- \(T = V^{T}\) — sağ sinqulyar vektorlar matrisinin transpozisiyası

## Düsturlar

1. Sağ sinqulyar vektorlar \(A^{T}A\) matrisinin xüsusi vektorlarıdır, sinqulyar qiymətlər isə həmin xüsusi qiymətlərin kvadrat köküdür:

\[
A^{T}A\, v_i = \lambda_i v_i, \qquad \sigma_i = \sqrt{\lambda_i}, \qquad \lambda_1 \ge \lambda_2 \ge 0
\]

\[
S = \begin{pmatrix} \sigma_1 & 0 \\ 0 & \sigma_2 \end{pmatrix}
\]

2. Xüsusi qiymətlər xarakteristik tənlikdən tapılır:

\[
\det(A^{T}A - \lambda I) = 0
\]

3. Hər \(v_i\) normallaşdırılır və \(T\) yığılır:

\[
\|v_i\| = 1, \qquad V = [\,v_1 \ \ v_2\,], \qquad T = V^{T}
\]

4. Sol sinqulyar vektorlar:

\[
u_i = \frac{1}{\sigma_i}\, A v_i \quad (\sigma_i > 0), \qquad U = [\,u_1 \ \ u_2\,]
\]

5. Yoxlama:

\[
U^{T}U = I, \qquad V^{T}V = I, \qquad UST = A
\]

**Qeyd.** \(u_i\) və \(v_i\) eyni anda \(-1\)-ə vurularsa, hasil dəyişmir. Sinqulyar qiymətlər azalan sıra ilə yazılır.

## Hesablama qaydası

1. \(A^{T}\)-ni, sonra \(A^{T}A\)-nı tapın.
2. \(\det(A^{T}A - \lambda I) = 0\) tənliyini həll edin.
3. \(\sigma_i = \sqrt{\lambda_i}\) ilə \(S\) matrisini yazın.
4. Hər \(\lambda_i\) üçün \(v_i\)-ni tapın, \(\|v_i\| = 1\) edin, \(V\) və \(T = V^{T}\) yazın.
5. \(u_i = Av_i / \sigma_i\) ilə \(U\)-nu tapın.
6. \(UST\) hasilinin \(A\)-ya bərabər olduğunu yoxlayın.

## Cavab
\[
A^{T}A = \begin{pmatrix} 5 & 3 \\ 3 & 5 \end{pmatrix}, \qquad \lambda_1 = 8,\ \lambda_2 = 2
\]

\[
S = \begin{pmatrix} 2\sqrt{2} & 0 \\ 0 & \sqrt{2} \end{pmatrix}
\]

\[
U = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}, \qquad
T = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}
\]
