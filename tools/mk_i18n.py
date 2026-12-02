import json,os
from strings import S
L=['hi','gu','es','fr','ar']
for i,c in enumerate(L,1):
    d={r[0]:r[i] for r in S}
    open(f'../assets/js/i18n/{c}.js','w',encoding='utf8').write('window.TRYON_I18N=window.TRYON_I18N||{};window.TRYON_I18N.%s=%s;\n'%(c,json.dumps(d,ensure_ascii=False)))
print(len(S),'strings x',len(L),'languages')
