# Usage and Quota

- **Are the quotas of different models consumed independently?** 

The available models in the package are consumed in parallel at different ratios, rather than independently. All TTS models are free for a limited time and do not consume package credits. ASR models deduct credits based on the duration of the input audio (the duration is counted to the nearest second and finally converted to hours for statistics). The table below lists the credit deduction per token for **Cache, input and output** of each model.

Language Model Language Model

<table>

<thead>
<tr>
<th>model</th>
<th>Input (Cache Hit) Token</th>
<th>Input (cache miss) Token</th>
<th>Output Token</th>
</tr>
</thead>
<tbody>
<tr>
<td>mimo-v2.6-pro</td>
<td>2.5 Credits</td>
<td>300 Credits</td>
<td>600 Credits</td>
</tr>
<tr>
<td>mimo-v2.6-flash</td>
<td>2 Credits</td>
<td>100 Credits</td>
<td>200 Credits</td>
</tr>
<tr>
<td>mimo-v2.6-pro-ultraspeed</td>
<td>25 Credits</td>
<td>3000 Credits</td>
<td>6000 Credits</td>
</tr>
</tbody>
</table>

ASR Model

<table>

<thead>
<tr>
<th>model</th>
<th>Input audio duration (h)</th>
</tr>
</thead>
<tbody>
<tr>
<td>mimo-v2.5-asr</td>
<td>30M Credits</td>
</tr>
</tbody>
</table>

The TTS series models are available for free for a limited time and will not consume your package credits.

- **What is the off-peak 0.8x coefficient**

To balance resource pressure and pass on benefits to users, the Credit consumption coefficient will be 0.8 times when using the model during off-peak hours (Beijing time 00:00-08:00, i. e. UTC 16:00-24:00).

For example, in a scenario where you use the mimo-v2.6-pro model and consume 10M Credits during peak hours, only 8M Credits will be consumed during off-peak hours.

- **What should I do if I'm worried that Credits will be consumed quickly since the usage is calculated based on Tokens?** 

   - We recommend that you check your historical token usage in each AI Agent framework before making a purchase, and select an appropriate plan based on your actual usage.

   - We have designed a Progress Bar system, and you can view the progress and make advance planning in the Token Plan.

   - **For the Individual plan**, we offer a package upgrade feature. Regardless of your current package usage, we will automatically convert your remaining Credits into an equivalent monetary value, allowing you to upgrade your plan by paying the price difference to get more Credits. **For the Team plan**, you can add seats mid-subscription. Meanwhile, we are also developing the shared usage package feature, so stay tuned.

- **What is the remaining value of a service package?** 

When you renew or upgrade your current unused Individual Plan, the system will calculate the equivalent value based on the Credits consumption of the current plan, and this remaining value will be used to offset part of the payment for the new plan. Please note that for users who participated in the platform's Credits giveaway activities before August 25,2026, and each subsequent package payment amount is less than ￥7 (domestic China) / 1$(overseas), the remaining value will be calculated based on your last actual payment, which can be viewed in the renewal/upgrade pop-up window for details.

Please note that the remaining value is factored into the calculation only when you manually renew or upgrade your subscription, or purchase the MiMo Claw add-on. Automatic renewals triggered by the system around your subscription’s expiration date are charged at the full amount, without any remaining-value credit.

- **Why are there still compensation Credits on my Token Plan page?** 

During the process of renewing your current plan, since the remaining value of your previous plan is higher than the value of the current plan, the platform will compensate you with Credits equivalent to the value of the price difference.
