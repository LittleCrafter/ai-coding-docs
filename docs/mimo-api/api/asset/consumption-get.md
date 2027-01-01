# Query Daily Consumption

## Request URL

```bash
https://api.xiaomimimo.com/v1/platform/usage/daily?start_date=2026-10-01&end_date=2026-10-02
```

## Request Header

This interface supports the following two authentication methods. Please select one of them and add it to the request header (this interface requires a regular API Key `sk-`):

**API Key 鉴权**

```json
api-key: $MIMO_API_KEY
```

**Bearer Authentication**

```json
Authorization: Bearer $MIMO_API_KEY
```

## Query Parameters

<table>

<thead>
<tr>
<th>Parameters</th>
<th>Type</th>
<th>Required</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>`start_date`</td>
<td>string</td>
<td>Yes</td>
<td>Start date, UTC calendar day, format: `YYYY-MM-DD`</td>
</tr>
<tr>
<td>`end_date`</td>
<td>string</td>
<td>Yes</td>
<td>End date, UTC calendar day, in the format of `YYYY-MM-DD`; the time span between this date and `start_date `shall not exceed 31 days</td>
</tr>
</tbody>
</table>

**Description**

- The query interval is a closed interval. `end_date `If it is later than today, the result will be returned based on the existing data.

- The earliest queryable date is 2026-09-01. An empty list will be returned without errors when the interval has no intersection with the queryable range (`end_date `is earlier than the start date, or `start_date `is later than today).

- There is no pagination, and all records within the range are returned at one time. Model records are listed before plugin records within the same day.

## response

#### 

**Description of the Amount Standard Returned by the Interface** 

Usage Consumption Amount (Post-discount Consumption Amount)

- Definition: The amount of consumption payable after the generation of inference requests and the deduction of discount benefits, but before the offset of bonus funds.

- Calculation formula: Discounted consumption amount = Original amount − Discount deduction amount

- Note: This interface only returns the consumption amount after discount, and does not return data related to the original amount, discount reduction, and bonus write-off; please query the above information through the daily bill interface.
