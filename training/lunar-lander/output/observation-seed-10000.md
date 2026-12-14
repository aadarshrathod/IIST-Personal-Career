# LunarLander setup observation — seed 10000

Ye values actual local environment `gymnasium==1.4.0`, `LunarLander-v3`, `render_mode="rgb_array"` aur `env.reset(seed=10000)` se aaye hain. Is observation par abhi koi action nahi liya gaya, isliye reward abhi generate nahi hua.

```text
[-0.0033128739, 1.4029059410, -0.3355909288, -0.3561874926,
  0.0038457650, 0.0760161802, 0.0, 0.0]
```

## 8 values ka meaning

1. `x = -0.0033128739` — lander pad ke centre se thoda left hai. Ye raw pixels nahi, environment-scaled coordinate hai.
2. `y = 1.4029059410` — lander landing pad reference se upar hai. Positive y ka matlab yahan upar.
3. `vx = -0.3355909288` — horizontal velocity left direction mein; negative sign left movement batata hai.
4. `vy = -0.3561874926` — vertical velocity neeche ki taraf; gravity ke saath falling direction negative hai.
5. `angle = 0.0038457650` — radians mein tilt; value zero ke bahut paas hai, yani lander almost seedha hai.
6. `angular_velocity = 0.0760161802` — rotation speed ka environment-scaled form; positive chhota rotation hai. Gymnasium ke note ke hisaab se raw rad/s ke liye is value ko 2.5 se multiply karte hain, roughly `0.19004 rad/s`.
7. `left/right leg contact 1 = 0.0` — pehli landing leg ground ko touch nahi kar rahi.
8. `left/right leg contact 2 = 0.0` — doosri landing leg bhi ground ko touch nahi kar rahi.

## Scaling

- Observation space bounds: `x,y ∈ [-2.5, 2.5]`, `vx,vy ∈ [-10,10]`, `angle ∈ [-2π,2π]`, angular velocity `[-10,10]`, aur dono contact flags `[0,1]`.
- `x` aur `y` viewport/pad reference ke around normalized hain; `vx` aur `vy` raw Box2D velocity ko viewport size aur `FPS=50` se scale karke bante hain.
- `angle` radians mein hai. Angular velocity intentionally unusual scaled units mein hai: source code `20 * raw_angular_velocity / 50` karta hai, isliye raw rad/s nikalne ke liye `×2.5`.
- Contact flags booleans ka float form hain: `0.0 = no contact`, `1.0 = contact`.

## 4 discrete actions

- `0` — kuch nahi / no-op
- `1` — left orientation engine fire
- `2` — main engine fire; lander ko upar thrust deta hai
- `3` — right orientation engine fire

## Reward ka simple Hinglish meaning

Har `step(action)` ke baad reward milta hai aur episode ka total reward sabhi step rewards ka sum hota hai. Lander pad ke paas aaye, dheere move kare, seedha rahe aur legs ground touch karein to reward shaping better hoti hai. Har leg contact shaping mein `+10` deta hai. Side engine chalane par har frame `-0.03` fuel cost aur main engine par `-0.30` cost lagti hai. Crash par episode reward `-100`, safe landing par `+100` milta hai. Official solution threshold total score `200` hai.

Pehle step mein shaping ka previous value nahi hota, isliye actual reward action aur us step ke result ke baad hi read karna chahiye.
