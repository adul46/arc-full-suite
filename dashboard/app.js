const RPC_URL      = document.getElementById("rpc-url");
const EXPLORER_URL = "https://testnet.arcscan.app";
let wallets        = [];

async function rpcCall(method, params = []) {
  try {
    const res = await fetch(RPC_URL.value, {
      method:  "POST",
      headers: { "Content-Type": "application/json" },
      body:    JSON.stringify({ jsonrpc: "2.0", method, params, id: 1 })
    });
    return await res.json();
  } catch (e) {
    return null;
  }
}

async function checkNetwork() {
  const badge  = document.getElementById("network-status");
  const result = await rpcCall("net_version");
  if (result && result.result) {
    badge.textContent  = "🟢 Connected";
    badge.className    = "badge badge-online";
  } else {
    badge.textContent  = "🔴 Offline";
    badge.className    = "badge badge-offline";
  }
}

async function fetchNetworkStats() {
  const blockRes = await rpcCall("eth_blockNumber");
  if (blockRes && blockRes.result) {
    document.getElementById("latest-block").textContent =
      "#" + parseInt(blockRes.result, 16).toLocaleString();
  }

  const gasRes = await rpcCall("eth_gasPrice");
  if (gasRes && gasRes.result) {
    const gwei = (parseInt(gasRes.result, 16) / 1e9).toFixed(4);
    document.getElementById("gas-price").textContent = gwei + " Gwei";
  }
}

async function fetchWalletData(address) {
  const [balRes, txRes] = await Promise.all([
    rpcCall("eth_getBalance",          [address, "latest"]),
    rpcCall("eth_getTransactionCount", [address, "latest"])
  ]);

  const balance  = balRes && balRes.result
    ? (parseInt(balRes.result, 16) / 1e18).toFixed(6)
    : "0.000000";
  const txCount  = txRes && txRes.result
    ? parseInt(txRes.result, 16)
    : 0;

  return { balance, txCount };
}

async function refreshAll() {
  await checkNetwork();
  await fetchNetworkStats();

  const tbody    = document.getElementById("wallet-tbody");
  tbody.innerHTML = "";

  let totalTxs   = 0;

  for (let i = 0; i < wallets.length; i++) {
    const address    = wallets[i];
    const { balance, txCount } = await fetchWalletData(address);
    totalTxs        += txCount;

    const balColor   = parseFloat(balance) > 0 ? "#00ff88" : "#ff4444";
    tbody.innerHTML += `
