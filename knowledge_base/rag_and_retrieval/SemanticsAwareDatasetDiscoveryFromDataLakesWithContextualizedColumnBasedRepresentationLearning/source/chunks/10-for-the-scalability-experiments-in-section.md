# For the scalability experiments, in Section

For the scalability experiments, in Section 5.3 we experiment with
the 4 efficiency techniques on Starmie on the SANTOS Large and
WDC benchmarks. In Figure 10(a), we show the experiment on
SANTOS Large as we increase k from 10 to 60. In Figure 16, we show
the same experiment on 1M of the WDC tables. The trends across
both figures are similar, with the HNSW index having the fastest
query time, followed by LSH index, Pruning, then Linear. However
here, HNSW index has a much more impressive performance with
the query time remaining around 250 ms as k increases to 60, which
is 3000X faster than Linear and 400X faster than LSH index. Thus,

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|0.<br>0. MAP@k<br>0.<br>0.<br>0.<br>ATO,|9<br>8<br>7<br>6<br>5<br>(<br>an|Col18|Col19|Col20|Col21|Col22|Col23|Col24|Col25|Col26|Col27|Col28|Col29|Col30|Col31|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||**a)**<br>**  n**<br>**  e**|4-7<br>_ 𝑀_<br>**  -d**<br>**  i**|_ 𝐴𝑃_<br>**  ep**<br>**  al**|8<br> @<br>**  th**<br>**   c**|-1<br>N<br>_𝑘_<br>**   A**<br>**   l**|um<br>**of**<br>**   n**<br>|1<br>ber<br>** di**<br>**   al**<br>**   n**|1-1<br> of<br>** f**<br>**   ys**<br>**   s**|3<br>  Colu<br>** eren**<br>**   es o**<br>**    on**|14-1<br>  mns<br>** t # **<br>**    f** ~~S~~<br>**     he**|6<br> **Co**<br>~~tar~~|1<br>**ls**<br>~~m~~|6-2<br>~~ie~~|0<br>~~**, S**~~|0<br>~~**, S**~~|0<br>~~**, S**~~|3.<br>**b)** <br>|8K-<br>_ 𝑀_<br>|4K<br><br>_ 𝐴𝑃_<br>~~**   erl**~~|4K-4.<br> <br>@_𝑘_ <br>~~**   c**~~|6K<br>4<br>Numb<br>**of d**<br>~~**    as**~~|.6K-4<br>er o<br>** ife**<br>~~**     w**~~|.7K <br> f Ro<br>** re**<br>~~**      v**~~|4.7<br>  ws<br>** nt**<br>~~**      r**~~|K-4<br>**  #**<br>|.7K<br>**   Ro**<br>~~**       h**~~|**   w**<br>~~**       e**~~|.7K<br>**   s**<br>~~**        n**~~|-5K<br>~~**        m**~~|-5K<br>~~**        m**~~|
||**a)**<br>**  n**<br>**  e**|4-7<br>_ 𝑀_<br>**  -d**<br>**  i**|_ 𝐴𝑃_<br>**  ep**<br>**  al**|8<br> @<br>**  th**<br>**   c**|-1<br>N<br>_𝑘_<br>**   A**<br>**   l**|um<br>**of**<br>**   n**<br>|1<br>ber<br>** di**<br>**   al**<br>**   n**|1-1<br> of<br>** f**<br>**   ys**<br>**   s**|3<br>  Colu<br>** eren**<br>**   es o**<br>**    on**|14-1<br>  mns<br>** t # **<br>**    f** ~~S~~<br>**     he**|** T**||<br>|<br>**  m**|<br>**  m**|<br>**  m**|<br>|<br>|<br>** rk**|<br>|||||||||||

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|0.5<br>0.6<br><br><br>**(c**<br>~~**         of**~~|||||||||||||||||||
|0.5<br>0.6<br><br><br>**(c**<br>~~**         of**~~|**)** <br>~~**          c**~~|_ 𝑀_<br>~~**          l**~~|<br>|0-1<br>P<br>_ 𝐴𝑃_<br>|erc<br> @<br> **n**|1<br>ent<br>_𝑘_**o**<br>**s,**|1-2<br>ag<br>**f**<br>** nu**|2<br>e o<br>** di**<br>** m**|2<br> f Nu<br>** fer**<br>** b**|5-3<br>  m<br>** e**<br>** er**|3<br>  eric<br>** nt**<br>**  of**|3<br>   Co<br>**  %**<br>**   r**|3-5<br>   lum<br>**   Nu**<br>**   ow**|0<br>   ns<br>**   m**<br>**   s,**|5<br>    (%<br>**   . C**<br>**    a**|3-7<br>    )<br>**    ol**<br>**    nd**|1<br>**    s**<br>**     p**|1<br>**    s**<br>**     p**|
|0.5<br>0.6<br><br><br>**(c**<br>~~**         of**~~|**)** <br>~~**          c**~~||||||||||||||||||
