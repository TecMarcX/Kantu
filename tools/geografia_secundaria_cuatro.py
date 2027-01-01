"""Cartografía escolar para las actividades de cuarto grado de secundaria.
Contornos simplificados y recortados de Natural Earth a escala 1:110 millones.
Línea de costa y contornos de dominio público, sin valor de deslinde territorial. Norte hacia arriba.
https://www.naturalearthdata.com/downloads/110m-physical-vectors/110m-land/
https://www.naturalearthdata.com/downloads/110m-cultural-vectors/110m-admin-0-countries/
"""
from figures import SVG as Lienzo, ink as tinta, white as blanco, gray as gris, blue as azul, mint as verde, violet as morado
from geografia_secundaria_dos import _encabezado as titulo, _barras as barras, _fichas as tarjetas, _tramos as franjas, _cuadros as cuadros

contorno_peru = (
    'M208 108 L201 107 L199 109 L192 110 L182 116 L182 120 L180 123 L180 128 L175 130 L175 134 L173 136 L177 144 L181 149 L180 152 L185 153 L189 158 L196 158 L203 153 L203 166 L207 167 L212 165 L219 179 L217 182 L217 188 L217 196 L213 200 L215 203 L213 206 L216 213 L211 223 L209 227 L204 229 L196 224 L195 221 L178 212 L162 203 L155 197 L152 190 L153 188 L146 176 L137 160 L129 143 L126 139 L123 133 L116 127 L110 124 L113 120 L109 112 L111 106 L118 100 L119 104 L117 106 L117 109 L121 108 L124 109 L128 114 L133 110 L134 104 L140 97 L150 93 L159 84 L162 79 L161 72 L163 71 L169 75 L172 79 L176 82 L181 91 L187 92 L192 89 L195 91 L200 90 L207 94 L201 103 L204 103 L208 108 Z',
)

from geografia_secundaria_tres import matriz

costa_asia = (
    'M334 61 L334 63 L330 66 L326 70 L324 71 L321 73 L319 73 L317 72 L314 74 L313 75 L312 74 L311 75 L310 76 L310 78 L309 79 L308 79 L307 80 L306 81 L304 82 L304 83 L305 84 L307 85 L309 88 L310 90 L310 93 L309 95 L306 95 L304 96 L302 97 L301 95 L302 93 L301 90 L303 90 L301 87 L299 87 L298 87 L297 87 L297 86 L298 85 L298 84 L299 83 L298 82 L297 82 L296 81 L292 82 L290 83 L287 84 L288 83 L288 82 L290 80 L288 78 L286 79 L283 81 L281 83 L279 83 L277 84 L279 86 L281 87 L281 88 L283 89 L286 87 L289 88 L290 88 L291 90 L287 90 L286 92 L283 93 L282 95 L285 97 L286 100 L287 102 L289 104 L289 106 L287 107 L288 109 L290 110 L289 112 L289 114 L287 114 L285 118 L283 121 L280 125 L277 127 L273 130 L270 130 L268 131 L267 130 L266 132 L262 133 L259 134 L258 137 L256 137 L256 135 L256 134 L253 133 L251 133 L248 136 L246 138 L245 140 L247 143 L250 147 L252 149 L254 151 L255 156 L255 161 L252 163 L249 165 L247 167 L244 170 L243 168 L243 166 L241 164 L239 164 L238 163 L237 160 L234 158 L232 158 L232 156 L230 156 L230 159 L228 163 L227 166 L227 168 L229 168 L230 171 L231 173 L232 175 L234 175 L235 177 L236 177 L238 179 L239 180 L239 182 L239 184 L239 185 L239 186 L240 187 L241 190 L241 191 L239 191 L237 189 L233 186 L233 185 L231 183 L231 181 L230 179 L230 177 L230 176 L229 175 L228 173 L227 172 L225 170 L225 172 L224 171 L225 169 L226 166 L225 164 L226 162 L225 160 L225 157 L224 156 L223 152 L223 149 L222 146 L220 148 L217 150 L215 149 L214 149 L215 145 L214 143 L212 139 L212 138 L211 138 L209 136 L208 134 L208 133 L207 131 L206 130 L204 130 L204 131 L203 132 L202 132 L201 132 L200 132 L199 133 L197 133 L194 133 L194 135 L193 137 L189 139 L186 142 L184 144 L181 146 L181 147 L180 148 L177 149 L176 149 L175 151 L176 155 L176 157 L175 160 L175 165 L173 165 L172 167 L173 168 L170 169 L170 171 L168 172 L166 169 L165 165 L164 162 L163 161 L161 158 L160 155 L160 153 L158 149 L156 143 L156 140 L156 136 L155 134 L151 135 L149 135 L146 132 L147 131 L146 129 L143 127 L141 126 L140 124 L138 122 L133 123 L129 123 L125 123 L120 122 L117 122 L114 121 L112 118 L111 117 L109 118 L106 119 L103 118 L100 116 L98 115 L96 113 L94 109 L92 109 L91 108 L90 109 L88 109 L89 110 L88 111 L89 113 L90 116 L92 116 L92 117 L94 119 L94 120 L94 121 L94 122 L95 122 L95 123 L96 124 L96 122 L96 120 L97 120 L98 121 L98 123 L97 124 L98 125 L98 126 L100 126 L103 126 L104 126 L106 124 L108 122 L110 120 L111 119 L111 120 L111 121 L111 124 L112 125 L114 127 L116 127 L117 127 L118 129 L119 130 L120 130 L120 131 L119 133 L118 134 L117 136 L115 136 L115 137 L114 138 L115 140 L114 140 L113 140 L111 142 L111 143 L111 144 L109 143 L108 144 L108 145 L107 146 L105 146 L103 147 L102 147 L100 148 L99 149 L99 150 L97 151 L92 152 L90 154 L89 155 L88 154 L86 156 L85 156 L82 156 L82 157 L81 157 L80 157 L80 158 L79 158 L78 159 L76 158 L75 157 L75 155 L75 154 L74 152 L73 151 L74 151 L74 150 L74 149 L74 148 L73 147 L73 146 L72 145 L71 144 L70 141 L69 139 L69 153 L71 155 L72 156 L73 157 L75 158 L75 159 L75 160 L74 161 L75 162 L76 162 L76 163 L77 165 L79 165 L81 164 L84 164 L87 163 L88 162 L89 162 L91 162 L93 161 L94 161 L95 160 L97 160 L97 161 L96 163 L96 164 L96 165 L95 168 L94 171 L92 175 L90 179 L87 182 L84 186 L81 188 L77 191 L75 193 L72 197 L71 198 L71 199 L69 200 L69 77 L71 76 L71 75 L70 73 L69 73 L69 61 Z',
    'M322 197 L323 202 L326 204 L328 201 L331 199 L334 199 L336 200 L338 201 L341 202 L346 203 L351 205 L353 207 L354 208 L355 210 L359 211 L360 213 L357 213 L358 215 L360 217 L362 220 L364 220 L364 221 L366 222 L365 222 L368 223 L367 224 L366 224 L365 224 L363 223 L360 223 L358 221 L356 220 L355 217 L351 216 L349 217 L347 218 L348 220 L346 221 L344 220 L341 220 L339 218 L336 217 L335 218 L332 218 L333 216 L335 215 L334 212 L333 209 L327 207 L325 207 L321 204 L320 206 L319 206 L319 205 L319 204 L317 202 L319 201 L321 201 L321 200 L317 200 L316 199 L314 198 L313 197 L316 196 L318 195 L322 196 L322 197 Z',
    'M278 189 L281 192 L278 192 L277 194 L277 196 L275 198 L275 201 L273 206 L273 205 L270 206 L269 204 L267 204 L266 203 L262 204 L261 203 L260 203 L257 202 L257 199 L256 198 L254 195 L254 193 L254 190 L256 188 L258 189 L260 189 L260 187 L262 186 L265 185 L267 183 L268 181 L269 180 L272 179 L274 177 L275 175 L276 175 L278 176 L278 177 L279 178 L282 179 L282 180 L280 180 L280 181 L278 182 L277 185 L279 188 L278 189 Z',
    'M298 190 L296 193 L294 193 L291 193 L287 193 L284 193 L284 196 L286 198 L288 197 L293 196 L293 197 L292 197 L290 198 L288 200 L291 203 L290 204 L293 207 L293 209 L291 210 L290 209 L291 207 L289 208 L288 207 L288 206 L286 204 L287 202 L285 202 L285 206 L285 210 L283 210 L282 209 L283 207 L283 204 L281 204 L281 202 L282 200 L282 198 L283 194 L284 193 L286 190 L288 191 L292 192 L295 192 L298 190 Z',
    'M245 211 L242 211 L240 208 L237 206 L235 204 L233 202 L232 200 L230 196 L228 194 L227 191 L226 189 L223 187 L222 185 L220 183 L217 180 L217 179 L218 179 L223 179 L225 182 L227 184 L229 185 L231 188 L234 188 L236 190 L238 193 L240 194 L239 196 L240 197 L241 197 L242 199 L243 201 L245 201 L246 203 L245 206 L245 211 Z',
    'M341 89 L340 91 L340 93 L339 95 L336 96 L331 96 L327 99 L325 98 L325 96 L320 97 L317 98 L314 98 L317 100 L315 105 L313 106 L312 105 L312 103 L311 102 L310 100 L312 99 L314 97 L316 96 L318 94 L324 93 L327 94 L329 88 L331 90 L335 87 L337 86 L339 82 L338 79 L339 77 L342 77 L344 81 L343 83 L341 86 L341 89 Z',
    'M288 142 L289 143 L290 142 L290 143 L290 144 L291 146 L290 148 L288 149 L288 151 L289 154 L290 154 L291 154 L295 155 L294 157 L295 157 L295 159 L293 157 L292 156 L291 157 L289 155 L287 156 L286 155 L286 154 L287 153 L286 152 L285 153 L284 152 L284 151 L284 148 L285 149 L285 144 L286 142 L288 142 Z',
    'M312 231 L313 230 L314 229 L316 229 L318 228 L318 227 L316 226 L318 226 L319 226 L321 228 L323 228 L324 228 L326 229 L327 228 L328 228 L329 228 L330 229 L329 231 L343 231 L343 230 L343 229 L344 228 L344 226 L344 225 L345 224 L346 226 L346 228 L347 228 L347 229 L348 231 Z',
    'M301 170 L302 172 L302 174 L301 176 L300 174 L299 175 L299 177 L299 178 L295 177 L295 175 L295 173 L294 172 L293 173 L292 173 L290 175 L289 174 L290 171 L292 171 L293 170 L294 171 L296 170 L297 169 L299 169 L299 167 L301 168 L301 169 L301 170 Z',
    'M253 213 L258 214 L259 212 L264 214 L265 216 L269 216 L272 218 L269 219 L266 218 L264 218 L261 218 L258 217 L255 216 L253 216 L252 216 L247 215 L247 214 L244 214 L246 211 L249 211 L251 212 L253 212 L253 213 Z',
    'M371 210 L370 210 L369 211 L368 211 L366 212 L365 212 L363 211 L361 210 L364 210 L365 210 L366 208 L366 210 L368 210 L369 209 L370 208 L370 206 L371 206 L371 210 Z',
    'M296 223 L294 224 L293 223 L294 222 L295 220 L297 219 L298 219 L300 218 L302 218 L303 218 L304 218 L303 219 L300 220 L298 221 L296 223 Z',
    'M349 69 L351 70 L353 68 L353 72 L349 72 L347 75 L343 73 L341 76 L338 76 L338 74 L339 71 L342 71 L343 67 L344 65 L347 68 L349 69 Z',
    'M299 160 L300 163 L298 162 L298 163 L298 165 L297 165 L297 163 L296 163 L296 162 L297 162 L297 161 L296 159 L298 159 L299 160 Z',
    'M308 191 L307 193 L306 193 L306 195 L307 196 L306 197 L305 195 L304 191 L305 189 L306 188 L306 190 L307 190 L308 191 Z',
    'M295 165 L294 166 L293 168 L292 169 L290 167 L291 166 L292 165 L292 163 L293 163 L293 165 L295 162 L295 165 Z',
    'M324 97 L324 98 L323 100 L321 99 L320 100 L319 102 L318 101 L318 99 L319 98 L321 98 L322 97 L324 97 Z',
    'M278 217 L279 218 L281 218 L282 219 L278 219 L277 220 L275 220 L276 218 L277 218 L278 217 Z',
    'M178 177 L176 177 L175 175 L174 171 L176 166 L177 168 L179 170 L180 173 L180 176 L178 177 Z',
    'M258 141 L255 143 L253 142 L253 139 L254 138 L257 137 L259 137 L259 138 L258 140 L258 141 Z',
    'M292 217 L291 219 L287 219 L284 219 L284 218 L286 218 L288 218 L289 218 L292 217 Z',
    'M312 203 L313 205 L311 204 L309 204 L307 204 L305 204 L306 202 L309 202 L312 203 Z',
    'M280 168 L276 170 L278 168 L280 167 L281 165 L283 162 L283 164 L281 166 L280 168 Z',
    'M289 160 L291 161 L292 161 L292 163 L291 164 L289 165 L289 163 L289 162 L289 160 Z',
    'M287 130 L286 132 L285 130 L284 127 L286 125 L288 122 L289 123 L289 125 L287 130 Z',
    'M286 223 L285 223 L281 221 L284 221 L285 222 L286 222 L286 223 Z',
    'M324 212 L323 214 L322 212 L323 211 L323 210 L324 210 L324 212 Z',
    'M304 204 L303 205 L301 204 L300 203 L303 203 L304 204 Z',
    'M371 204 L369 203 L367 202 L368 201 L370 202 L371 203 Z',
    'M288 157 L287 160 L286 158 L285 156 L287 156 L288 157 Z',
    'M348 61 L348 63 L346 62 L344 64 L344 62 L344 61 Z',
    'M90 231 L90 230 L91 228 L92 229 L93 231 Z',
)

costa_oceania = (
    'M190 117 L192 119 L194 118 L195 120 L197 121 L196 122 L197 125 L198 126 L199 127 L199 130 L199 131 L200 133 L204 135 L207 136 L209 138 L208 139 L210 141 L212 144 L213 143 L215 145 L216 144 L216 147 L219 149 L220 151 L223 153 L224 156 L224 157 L224 159 L226 162 L225 165 L225 166 L224 169 L224 171 L223 173 L222 176 L219 178 L218 180 L217 182 L215 184 L214 186 L213 188 L213 190 L213 191 L211 193 L207 193 L204 194 L202 195 L200 196 L197 195 L195 195 L196 193 L194 193 L191 196 L188 195 L186 194 L184 194 L180 193 L178 191 L177 189 L176 187 L175 186 L171 186 L172 184 L172 182 L170 184 L167 185 L169 183 L169 181 L170 179 L170 177 L167 180 L165 181 L164 183 L161 182 L161 180 L159 178 L157 177 L158 176 L153 174 L151 174 L147 173 L141 173 L137 174 L133 175 L129 175 L125 177 L122 177 L122 179 L120 180 L117 180 L115 181 L112 180 L110 180 L107 181 L105 182 L104 182 L102 183 L101 184 L98 184 L96 184 L92 182 L90 181 L90 179 L92 179 L93 178 L92 177 L93 175 L92 173 L91 170 L90 168 L90 166 L89 164 L89 163 L87 162 L87 160 L85 157 L84 156 L86 157 L85 154 L86 155 L87 156 L87 155 L86 152 L85 151 L84 150 L85 149 L86 148 L86 146 L86 144 L87 142 L87 144 L89 142 L92 141 L93 140 L96 139 L98 139 L99 139 L101 138 L104 137 L105 136 L107 136 L111 136 L113 134 L113 132 L115 131 L116 130 L116 128 L118 125 L120 128 L121 127 L120 126 L121 124 L123 125 L123 123 L125 121 L126 120 L128 119 L128 118 L129 119 L129 118 L131 118 L132 117 L135 119 L137 120 L139 120 L141 121 L141 119 L142 116 L144 116 L143 115 L145 113 L147 112 L149 112 L152 112 L152 110 L149 109 L151 109 L153 109 L155 111 L158 112 L159 111 L161 112 L163 111 L165 112 L166 111 L167 112 L166 114 L165 115 L164 116 L164 117 L163 118 L162 120 L162 121 L165 123 L168 124 L169 125 L172 127 L173 127 L175 127 L175 128 L179 129 L181 128 L182 127 L182 125 L183 123 L184 121 L183 119 L184 119 L183 117 L184 114 L184 113 L185 111 L185 109 L185 108 L187 107 L188 109 L188 111 L189 111 L189 112 L190 114 L190 116 L190 117 Z',
    'M157 77 L158 82 L162 84 L165 81 L169 79 L172 79 L175 80 L178 81 L181 82 L187 84 L194 86 L196 87 L198 89 L199 91 L205 93 L206 94 L202 95 L203 97 L206 99 L209 102 L211 102 L210 104 L213 104 L212 105 L216 106 L215 107 L213 107 L212 106 L209 106 L206 105 L203 103 L201 102 L199 99 L195 98 L192 99 L189 100 L190 102 L187 103 L185 102 L181 102 L178 100 L175 99 L174 100 L169 100 L171 98 L173 97 L172 93 L171 91 L164 88 L161 88 L156 85 L155 86 L153 87 L152 85 L152 84 L150 82 L154 81 L156 81 L151 81 L149 79 L146 78 L145 77 L149 76 L151 75 L157 76 L157 77 Z',
    'M126 69 L123 72 L121 73 L117 72 L111 72 L108 73 L108 75 L111 78 L113 77 L119 76 L119 77 L118 77 L116 78 L113 80 L116 84 L116 85 L119 88 L119 90 L117 91 L115 90 L117 88 L114 89 L113 88 L113 87 L111 85 L111 82 L109 83 L109 86 L109 91 L107 91 L105 91 L106 88 L106 85 L104 85 L103 82 L105 80 L105 78 L107 73 L108 72 L111 69 L113 70 L118 71 L122 71 L125 68 L126 69 Z',
    'M299 187 L302 191 L302 189 L304 189 L304 192 L307 193 L309 193 L311 192 L313 192 L312 195 L311 197 L309 197 L308 198 L308 199 L307 200 L306 201 L304 204 L302 205 L301 204 L300 204 L302 201 L300 199 L297 198 L297 197 L299 196 L300 193 L300 191 L298 189 L297 187 L294 185 L292 182 L294 182 L296 184 L298 185 L299 187 Z',
    'M294 202 L295 204 L297 202 L298 204 L298 205 L297 207 L295 209 L293 210 L294 212 L291 212 L288 213 L287 215 L285 218 L283 220 L281 220 L278 220 L275 219 L272 219 L271 218 L273 216 L277 213 L280 212 L282 211 L285 209 L287 207 L289 205 L290 204 L291 203 L293 201 L294 202 Z',
    'M100 68 L104 71 L100 71 L99 73 L99 76 L96 78 L95 81 L94 86 L94 85 L90 87 L88 85 L86 84 L84 83 L80 85 L78 83 L76 83 L73 83 L73 79 L71 78 L69 75 L69 73 L69 71 L69 69 L71 67 L74 68 L77 68 L77 65 L79 65 L83 64 L86 61 L100 61 L98 63 L101 66 L100 68 Z',
    'M220 91 L218 91 L218 92 L216 93 L214 93 L212 93 L209 93 L207 92 L207 91 L211 91 L212 91 L213 89 L214 91 L216 91 L217 90 L219 89 L218 87 L220 87 L221 87 L221 89 L220 91 Z',
    'M197 202 L200 203 L202 203 L205 202 L207 202 L207 206 L206 207 L206 210 L204 209 L202 211 L201 211 L199 211 L197 208 L196 206 L194 203 L195 202 L197 202 Z',
    'M123 106 L120 106 L120 105 L122 103 L125 102 L125 101 L129 100 L131 100 L132 100 L133 100 L132 101 L128 102 L125 103 L123 106 Z',
    'M273 143 L272 144 L270 143 L267 142 L265 140 L263 138 L262 137 L264 137 L266 138 L267 139 L268 140 L271 142 L273 143 Z',
    'M224 88 L223 89 L222 87 L221 86 L220 84 L218 83 L215 82 L216 81 L218 82 L219 83 L221 84 L222 85 L224 86 L224 88 Z',
    'M138 70 L138 73 L136 72 L136 74 L137 76 L136 76 L135 74 L134 70 L134 68 L135 67 L136 68 L138 69 L138 70 Z',
    'M69 95 L74 95 L75 94 L82 95 L83 98 L88 98 L93 100 L89 101 L85 100 L82 100 L78 100 L75 99 L71 98 L69 98 Z',
    'M234 95 L233 95 L231 94 L230 92 L229 90 L229 89 L230 90 L231 91 L232 93 L234 94 L234 95 Z',
    'M100 99 L102 100 L104 100 L105 101 L101 102 L98 102 L96 102 L97 100 L99 100 L100 99 Z',
    'M313 128 L314 129 L313 131 L311 131 L309 131 L309 129 L310 128 L312 129 L313 128 Z',
    'M118 99 L117 101 L112 102 L107 101 L107 100 L110 100 L112 100 L115 100 L118 99 Z',
    'M316 126 L314 127 L313 126 L315 125 L316 125 L318 124 L318 126 L316 126 Z',
    'M251 105 L250 105 L248 104 L247 104 L247 103 L249 103 L251 104 L251 105 Z',
    'M144 83 L146 86 L143 84 L140 84 L138 84 L135 84 L136 83 L141 82 L144 83 Z',
    'M273 121 L274 123 L273 123 L272 123 L271 122 L271 120 L273 121 Z',
    'M110 106 L109 106 L104 104 L107 103 L109 104 L110 105 L110 106 Z',
    'M254 104 L253 104 L251 102 L250 100 L251 100 L253 102 L254 104 Z',
    'M248 100 L245 99 L243 98 L242 97 L244 97 L247 99 L248 100 Z',
    'M159 93 L158 95 L157 93 L158 92 L159 91 L159 92 L159 93 Z',
    'M256 107 L257 108 L254 108 L253 106 L255 106 L256 107 Z',
    'M239 97 L237 96 L236 95 L236 94 L238 96 L239 97 Z',
    'M133 84 L132 86 L129 85 L129 84 L132 83 L133 84 Z',
    'M319 126 L318 126 L318 124 L319 124 L319 126 Z',
    'M276 125 L274 126 L273 124 L276 125 Z',
)

# Ubicaciones de referencia según las instituciones citadas en las fichas.
# Coordenadas de Asia y Oceanía contrastadas con el registro geográfico de la Unesco.
# https://data.unesco.org/explore/dataset/whc001/map/?flg=es
sitios = {
    9: ('Parque Nacional del Manu', -71.4, -12.0, 'Uso indirecto', 'Zonas de manejo', 'Revisar categoría, zona y condiciones vigentes'),
    10: ('Alto Purús y Reserva Comunal Purús', -71.8, -10.9, 'Bosques conectados', 'Distintas categorías', 'Las liberaciones acumuladas no son un censo'),
    11: ('Parque Nacional Cordillera Azul', -75.9, -7.1, 'Cuatro regiones', 'Comité de gestión', 'Asistencia, propuestas y seguimiento'),
    12: ('Bosque de Protección Alto Mayo', -77.6, -5.8, 'Parcelas de café', 'Cobertura anterior', 'Comparar el uso previo del suelo y el proyecto'),
    13: ('Pampa Galeras · Ayacucho', -74.4, -14.7, 'Puna y vicuñas', 'Participación comunal', 'Vigilar el hábitat y distribuir los beneficios'),
    14: ('Bosque de Pómac · Lambayeque', -79.76, -6.49, 'Bosque seco', 'Huaca El Oro', 'Conservar el entorno y la huella de Sicán'),
    16: ('Reserva Paisajística Nor Yauyos Cochas', -75.9, -12.25, 'Calendario local', 'Cultivos, fibra y turismo', 'Contar jornadas y revisar las condiciones del área'),
    19: ('Santa Rosa de Loreto · triple frontera', -69.95, -4.23, 'Plataforma fija', 'Atención por río', 'Distinguir personas, trámites y cobertura'),
    20: ('Purús · conectividad de Ucayali', -70.7, -9.77, 'Retorno a Pucallpa', 'Docentes y familiares', '380 personas en siete vuelos · diciembre de 2026'),
    21: ('Desaguadero · Puno', -69.04, -16.56, 'Piloto de atención', 'Entidades coordinadas', '2,45 horas equivalen a 147 minutos'),
    22: ('Cuenca del Titicaca · sector peruano', -69.6, -15.87, 'Plan al 2035', '49 medidas en Puno', 'Un lago compartido y distintas jurisdicciones'),
    24: ('Lima Centro · límites distritales', -77.04, -12.09, 'Acuerdos locales', 'Servicios municipales', 'Separar la jurisdicción del recorrido del servicio'),
    25: ('Sagarmatha · Himalaya de Nepal', 86.91, 27.97, 'Valles y glaciares', 'Comunidades sherpas', 'La distancia horizontal oculta desniveles'),
    26: ('Sundarbans · delta de la bahía de Bengala', 89.47, 21.84, 'Canales de marea', 'India y Bangladés', 'Contrastar áreas y porcentajes de manglar'),
    27: ('Irán · regiones áridas de Asia occidental', 54.99, 32.21, 'Agua subterránea', 'Acuerdos de reparto', 'El desnivel permite conducir agua por gravedad'),
    28: ('Gran Canal · llanuras orientales de China', 117.57, 34.07, 'Eje de transporte', 'Ciudades conectadas', 'Un tramo puede limitar toda la red'),
    29: ('Monte Fuji · isla de Honshu, Japón', 138.76, 35.4, 'Paisaje cultural', 'Miradores y recorridos', 'La vista y el significado requieren fuentes distintas'),
    30: ('Bali · terrazas de cultivo en Indonesia', 115.27, -8.37, 'Sistema subak', 'Riego cooperativo', 'El reparto conecta parcelas altas y bajas'),
    31: ('Malaca · enlace de rutas marítimas', 101.7, 2.6, 'Sumatra y Malasia', 'Comercio y cultura', 'Distinguir naves de paso y escalas en el puerto'),
    32: ('Singapur · jardín botánico urbano', 103.82, 1.32, 'Suelo urbano', 'Ciencia y educación', 'Medir el espacio disponible y el acceso real'),
    33: ('Gran Barrera · frente a Queensland', 147.7, -18.29, '147,7° E · 18,29° S', 'Noreste de Australia', 'La coordenada de referencia aclara la orientación'),
    34: ('Uluru y Kata Tjuta · Australia central', 131.0, -25.33, 'Llanura arenosa', 'Pueblo anangu', 'Respetar las decisiones sobre difusión cultural'),
    35: ('Kakadu · norte de Australia', 132.42, -12.43, 'Llanura inundable', 'Paisaje habitado', 'Comparar la misma estación en distintos años'),
    36: ('Fiordland · suroeste de Nueva Zelanda', 167.32, -45.04, 'Valles glaciares', 'Fiordos y lagos', 'Buscar la conexión de la entrada con el mar'),
    37: ('Kuk · tierras altas de Papúa Nueva Guinea', 144.33, -5.78, 'Humedal agrícola', 'Huellas del pasado', 'Una práctica antigua se interpreta en su contexto'),
    38: ('Atafu · Tokelau, en el Pacífico sur', -172.51, -8.56, 'Atolón bajo', 'Islotes y laguna', 'Proteger el agua y la continuidad de los servicios'),
    39: ('Levuka · isla de Ovalau, Fiyi', 178.83, -17.68, 'Puerto histórico', 'Frente marítimo', 'Usos actuales y conservación del patrimonio'),
    40: ('Islas Fénix · Kiribati, en el Pacífico sur', -172.65, -3.86, '408 250 km²', 'Agua y tierra emergida', 'El punto ubica el conjunto, no señala sus límites'),
    41: ('Balsares de Huanchaco · La Libertad', -79.12, -8.07, 'Totora y humedal', 'Pesca artesanal', 'Sostener el ambiente donde nace la práctica'),
    43: ('San Román · Puno', -70.13, -15.48, '22 puntos evaluados', '1 227 aves registradas', 'Una observación y una sospecha exigen distinto trato'),
    44: ('Sierra del Divisor · Ucayali y Loreto', -73.65, -7.39, 'Conservación', 'Resultado adicional', 'Contrastar con la evolución sin el proyecto'),
    48: ('Entorno de Pucallpa · Ucayali', -74.45, -8.4, 'Meandro fluvial', 'Cambios en la ribera', 'Medir el cambio y examinar escenarios'),
    51: ('Cuenca alta del río Cañete', -75.9, -12.4, 'Bofedales', 'Regulación del agua', 'Metas de intervención y cambios en época seca'),
    52: ('Andahuaylas · Apurímac', -73.36, -13.65, 'Comunidad de Puiso', 'Aportes de usuarios', 'Seguir los recursos y el agua almacenada'),
    60: ('Cuenca del Chancay-Huaral · Lima', -77.16, -11.45, 'Desmonte y cauce', 'Viviendas y cultivos', 'Evitar que vuelva a generarse el riesgo'),
    61: ('Ascensión · Huancavelica', -74.99, -12.78, 'Evaluación técnica', 'Redes de cuidado', 'Comparar servicios en opciones ya evaluadas'),
    62: ('Laguna Parón · Áncash', -77.68, -9.0, 'Memoria local', 'Estudios especializados', 'Un acuerdo requiere plazo, producto y responsable'),
}


def ubicar(hoja, numero):
    nombre, longitud, latitud, asunto, vinculo, nota = sitios[numero]
    titulo(hoja,nombre)
    if 25 <= numero <= 40:
        if numero < 33:
            costa, continente = costa_asia, 'Asia'
            x,y = 69+(longitud-41)*302/111, 61+(47-latitud)*170/60
        else:
            costa, continente = costa_oceania, 'Oceanía'
            x,y = 69+(longitud%360-109)*302/86, 61+(4-latitud)*170/54
        centro, ancho = 535, 275
        hoja.box(34,58,342,178,'#d6eeff',10)
    else:
        costa, continente = contorno_peru, 'Perú'
        x,y = 95+(longitud+83)*8.65, 62+(1-latitud)*8.65
        centro, ancho = 482, 370
        hoja.box(35,58,252,178,'#d6eeff',10)
    for trazo in costa:
        hoja.path(trazo,'#b4d9ad','#356857',1.1)
    hoja.dot(x,y,7.8,'#ac3f1d',blanco,2.6)
    hoja.text(50,87,'N',17,tinta)
    hoja.arrow(50,122,50,97,tinta,2.5)
    hoja.text(centro,87,continente,22,gris,w=ancho)
    hoja.text(centro,132,asunto,26,azul,w=ancho)
    hoja.text(centro,171,vinculo,23,verde,w=ancho)
    hoja.text(centro,218,'Ubicación referencial',18,gris,w=ancho)
    hoja.cap(nota)


def geografia_cuatro(clave):
    numero=int(clave)
    h=Lienzo((numero-1)%5)
    h.box(19,12,682,235,blanco,18)
    if numero in sitios:
        ubicar(h,numero)
    elif numero==1:
        matriz(h,'Dos capas de hielo · simulación',('Captura','Publicado','Área'),[('Capa A',('2022','2026','46 km²')),('Capa B',('2024','2025','42 km²'))],'Ordena por la fecha de observación')
    elif numero==2:
        titulo(h,'Leyenda de atenciones · tamaño proporcional al área')
        for i,(radio,n) in enumerate(((2,100),(4,400),(6,900))):
            x=150+210*i
            h.dot(x,132,radio*10,'#cbe9e1',verde,2)
            h.line(x,132,x+radio*10,132,azul,3)
            h.dot(x,132,3,azul)
            h.text(x,224,f'{n} · r = {radio} mm',21,tinta,w=188)
        h.cap('Triplicar el radio multiplica el área por nueve')
    elif numero==3:
        titulo(h,'Distritos simulados · proporción de hogares sin conexión')
        for i,(nombre,datos,rango,tono)in enumerate([('Norte','90 de 900','10 %','#a5d3ef'),('Sur','70 de 350','20 %','#2762a4'),('Otro','Sin encuesta','Sin dato','#e4e8ed')]):
            x=151+210*i
            h.box(x-93,69,186,90,tono,9)
            h.text(x,107,nombre,21,blanco if i==1 else tinta)
            h.text(x,139,rango,25,blanco if i==1 else tinta)
            h.text(x,209,datos,20,tinta)
        h.cap('Intervalos · de 10 a menos de 20 % y de 20 % a más')
    elif numero==4:
        barras(h,'Viaje y espera · minutos simulados',[('A',42),('B',47),('C',45)],'Umbral del ejemplo · hasta 45 minutos',' min',50)
        h.line(214+323*.9,63,214+323*.9,230,'#7d271b',3)
    elif numero==5:
        titulo(h,'Meridiano de 180° · el Pacífico en el centro')
        for i,rotulo in enumerate(('168° E','172° E','176° E','180°','176° O','172° O','168° O')):
            x=90+90*i
            h.line(x,99,x,196,azul if i==3 else '#b5cede',4 if i==3 else 2)
            h.text(x,85,rotulo,18,tinta,w=82)
            h.text(x,225,f'{168+i*4}°',20,verde)
        h.line(180,144,450,144,morado,6)
        h.dot(180,144,9,morado)
        h.dot(450,144,9,morado)
        h.cap('Escala hacia el este · de 172° a 184° hay 12°')
    elif numero==6:
        titulo(h,'Ribera simulada · cinco celdas de 10 m de lado')
        h.box(125,83,470,94,'#f3e4af',1)
        h.box(125,111.2,470,37.6,'#3389ba',1)
        for i in range(5):
            h.box(125+94*i,83,94,94,'none',0,tinta,2)
            h.text(172+94*i,137,'4 m',21,blanco)
        h.text(360,219,'Franja azul · 4 m de ancho por 50 m de largo',22,tinta,w=602)
        h.cap('El agua ocupa solo el 40 % de las cinco celdas')
    elif numero==7:
        barras(h,'Población y perímetro · ejemplo distrital',[('Inicio antiguo',8000),('Inicio ajustado',8600),('Final',8900)],'El cambio comparable usa el mismo territorio','',10000)
    elif numero==8:
        matriz(h,'Prioridad según el peso de la exposición',('60 %','40 %'),[('Sector A',('6,0','5,0')),('Sector B',('5,8','6,2'))],'Simulación · el resto del peso corresponde al aislamiento')
    elif numero==15:
        barras(h,'Emisiones simuladas · kg de CO2 equivalente',[('100 visitantes',1200),('150 visitantes',1350)],'Menos por persona y más en el total del ejemplo')
    elif numero==17:
        titulo(h,'Distrito ficticio · franja y límite internacional')
        h.box(89,74,539,123,'#dcf3e0',3)
        h.box(89,74,128,123,'#b1d3ed',3)
        h.line(89,74,89,197,morado,5)
        for x,y in ((130,104),(172,130),(135,166),(277,142),(380,106),(420,156),(508,112),(582,166)):
            h.dot(x,y,10,verde,blanco,2)
        h.text(151,224,'Franja',20,azul)
        h.text(420,224,'Resto del distrito',20,verde)
        h.cap('Línea morada · límite. Puntos · ocho poblados')
    elif numero==18:
        tarjetas(h,'Frontera con Ecuador · acuerdo de diciembre de 2026',[('Río Santiago','2 Tambos','Amazonas'),('Casitas','1 Tambo','Tumbes')],'Convenio para impulsar tres plataformas de servicio')
    elif numero==23:
        titulo(h,'Santa Rosa · un nombre en dos departamentos')
        h.box(40,60,238,175,'#d6eeff',10)
        for p in contorno_peru:
            h.path(p,'#b4d9ad','#356857',1.2)
        for x,y,nombre,detalle,tono in ((208,107,'Loreto','Servicios para poblados',azul),(205,227,'Tacna','Complejo de frontera',morado)):
            h.dot(x,y,7,tono,blanco,2)
            h.line(x+9,y,294,y,tono,2)
            h.text(325,y-27,nombre,24,tono,w=330,align='start')
            h.text(325,y+2,detalle,20,tinta,w=335,align='start')
        h.cap('Ubicaciones aproximadas · norte hacia arriba')
    elif numero==42:
        titulo(h,'Igual superficie simulada · distinta longitud de borde')
        h.box(118,65,126,126,'#b8ddad',1,verde,2)
        for x in (455,535):
            for y in (57,137):
                h.box(x,y,63,63,'#b8ddad',1,verde,2)
        h.text(181,226,'1 600 m de borde',22,verde)
        h.text(527,226,'3 200 m de borde',22,verde)
        h.cap('Ambos conjuntos tienen 16 hectáreas')
    elif numero==45:
        barras(h,'Personas por hora · supuesto de aula',[('32 buses',1760),('680 autos',1020)],'Multiplicar vehículos por ocupación media')
    elif numero==46:
        titulo(h,'Una conexión crea nuevos trayectos · esquema ficticio')
        for i in range(6):
            h.line(95+88*i,146,183+88*i,146,verde if i!=2 else morado,7)
        for i in range(7):
            h.dot(95+88*i,146,14,azul if i<3 else verde,blanco,3)
        h.text(183,97,'Red A · 4 km',22,azul)
        h.text(491,97,'Red B · 6 km',22,verde)
        h.text(315,205,'Enlace de 0,5 km',22,morado)
        h.cap('Siete destinos conectados · dibujo sin escala')
    elif numero==47:
        tarjetas(h,'Lima y Callao · acciones comunicadas por la ATU',[('23 dic. 2026','21 puntos','Rutas alternas'),('30 dic. 2026','88 puntos','Señalización')],'Comprobar si coinciden lugares y criterios')
    elif numero==49:
        franjas(h,'Inventario de glaciares · cordilleras evaluadas en 2026',[('Crítica',12),('En alerta',7),('Estable',1)],'Perú · 20 cordilleras según el Inaigem')
    elif numero==50:
        barras(h,'Oferta simulada bajo dos reducciones posibles',[('Referencia',800),('Menos 10 %',720),('Menos 25 %',600)],'Demanda del ejemplo · 660 unidades por temporada','',850)
        h.line(214+323*660/850,63,214+323*660/850,228,'#952914',3)
    elif numero==53:
        matriz(h,'Simulación de agua entregada según las pérdidas',('20 %','10 %'),[('Oferta 100',('80','90')),('Oferta 80',('64','72'))],'La meta es entregar al menos 70 unidades')
    elif numero==54:
        barras(h,'Paraderos · minutos acumulados sin sombra',[('90 × 8 min',720),('60 × 15 min',900)],'Minutos-persona · ejemplo simulado')
    elif numero==55:
        tarjetas(h,'Ejemplo de emisiones evitadas por eficiencia',[('Consumo','800 kWh','Ahorrados'),('Factor','0,2','kg por kWh'),('Reducción','160 kg','CO2 equivalente')],'Factor ficticio · contabilizar el cambio una sola vez')
    elif numero==56:
        franjas(h,'Asignación propuesta · millones de soles simulados',[('Adaptación',4),('Mitigación',3),('Por asignar',3)],'El compromiso financiero no prueba el desembolso')
    elif numero==57:
        franjas(h,'Recursos de gestión · miles de soles simulados',[('Prospectiva',180),('Correctiva',540),('Respuesta',180)],'Evitar riesgo nuevo y reducir el existente')
    elif numero==58:
        barras(h,'Distritos en riesgo muy alto · enero a marzo de 2027',[('Inundación',279),('Mov. en masa',876)],'Cenepred · un distrito puede integrar ambas listas')
    elif numero==59:
        franjas(h,'Origen de inundaciones · registro simulado',[('Pluvial',9),('Fluvial',4),('Por verificar',2)],'Distinguir lluvia acumulada y desborde de un río')
    elif numero==63:
        barras(h,'Difusión de avisos · centros del ejemplo',[('Destinatarios',50),('Recibieron',45),('Comprendieron',36)],'La recepción no garantiza la comprensión')
    elif numero==64:
        matriz(h,'Noviembre de 2026 · registros preliminares',('Emergencias','Afectados'),[('Lima',('153','715')),('Piura',('134','2 369'))],'INEI · distinguir eventos y personas afectadas')
    elif numero==65:
        barras(h,'Plan ficticio · acciones en cada fase',[('Plan',8),('Presupuesto',6),('Cronograma',4),('Ejecutadas',3)],'Tres de ocho acciones con ejecución acreditada')
    else:
        raise ValueError('Tema de geografía desconocido')
    return h.out()
