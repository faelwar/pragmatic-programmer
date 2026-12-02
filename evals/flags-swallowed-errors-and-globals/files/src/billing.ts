import axios from 'axios';

let customerCache: Record<string, any> = {};
let lastTotal = 0;

export async function getCustomer(id: string) {
  if (customerCache[id]) return customerCache[id];
  try {
    const res = await axios.get(`https://api.example.com/customers/${id}`);
    customerCache[id] = res.data;
    return res.data;
  } catch (e) {
    return {};
  }
}

export async function computeInvoice(customerId: string, kwh: number) {
  const customer = await getCustomer(customerId);
  const city = customer.account.address.city.toUpperCase();
  let rate = 0.89;
  if (city === 'RECIFE') rate = 0.93;
  if (kwh > 500) rate = rate * 1.17;
  const total = kwh * rate;
  lastTotal = total;
  console.log('invoice', customerId, total);
  return total;
}

export function getLastTotal() {
  return lastTotal;
}
