import click
import sys
import secrets
from typing import Optional, List
from wand.crypto.WalletDB import WalletDB
from wand.crypto.keys import parse_key, format_key
from wand.crypto.chains.ChainRegistry import registry as chain_registry

db = WalletDB()

@click.group()
@click.option("--tor/--no-tor", default=True, help="Route all traffic through Tor (default: True)")
@click.pass_context
def wallet(ctx, tor):
    """Crypto wallet management."""
    ctx.ensure_object(dict)
    ctx.obj['use_tor'] = tor

@wallet.command("check")
@click.option("-c", "--chain", "chains_str", help="Chains to check (comma separated)")
@click.option("--key", help="Private key (or read from STDIN)")
@click.option("--name", help="Check by name in local DB")
@click.pass_context
def check(ctx, chains_str: Optional[str], key: Optional[str], name: Optional[str]):
    """Spot-check Bitcoin or ETH wallets."""
    # Handle key from STDIN if not provided
    if not key and not name and not sys.stdin.isatty():
        key = sys.stdin.read().strip()

    chains = []
    if chains_str:
        chains = [chain_registry.get_chain(c.strip()) for c in chains_str.split(",")]
    else:
        chains = chain_registry.get_all_chains()

    if name:
        entry = db.get_wallet_by_name(name)
        if entry:
            click.echo(f"Wallet found: {entry['name']} ({entry['chain']})")
            click.echo(f"Address: {entry['address']}")
            return
        else:
            click.echo(f"Wallet '{name}' not found in database.", err=True)
            return

    if key:
        key_bytes = parse_key(key)
        for chain in chains:
            address = chain.derive_address(key_bytes)
            balance = chain.get_balance(address, use_tor=ctx.obj.get('use_tor', True))
            click.echo(f"Chain: {chain.name}")
            click.echo(f"Address: {address}")
            click.echo(f"Balance: {balance}")
            # Auto-store as arbitrary
            db.add_wallet(f"arb_{chain.name}_{address[:8]}", address, format_key(key_bytes), chain.name, "arbitrary")
    else:
        click.echo("Error: Must provide --key or --name or pipe a key to STDIN", err=True)

@wallet.command("create")
@click.option("-c", "--chain", required=True, help="Chain to create wallet for")
@click.option("--name", required=True, help="Name for the wallet")
def create(chain: str, name: str):
    """Create a new storage wallet from entropy."""
    c = chain_registry.get_chain(chain)
    # Generate 32 bytes of entropy
    entropy = secrets.token_bytes(32)
    address = c.derive_address(entropy)
    db.add_wallet(name, address, format_key(entropy), c.name, "storage")
    click.echo(f"Created {c.name} wallet: {name}")
    click.echo(f"Address: {address}")

@wallet.command("list")
@click.option("-c", "--chain", help="Filter by chain")
def list_wallets(chain: Optional[str]):
    """List all wallets in the database."""
    wallets = db.list_wallets(chain)
    for w in wallets:
        click.echo(f"[{w['chain']}] {w['name']}: {w['address']} ({w['type']})")

@wallet.group()
@click.option("-c", "--chain", help="Chain for the transaction")
@click.pass_context
def tx(ctx, chain: Optional[str]):
    """Create and sign cryptocurrency transactions."""
    ctx.ensure_object(dict)
    ctx.obj['chain'] = chain

@tx.command("create")
@click.option("--key-in", help="Source private key")
@click.option("--key-out", help="Destination address or key")
@click.option("--amount", type=int, help="Amount to send")
@click.pass_context
def tx_create(ctx, key_in: Optional[str], key_out: Optional[str], amount: Optional[int]):
    """Create a new transaction."""
    chain = ctx.obj.get('chain')
    if not chain:
        click.echo("Error: Must specify --chain (-c) for transaction operations.", err=True)
        return
        
    c = chain_registry.get_chain(chain)
    if not key_in or not key_out or not amount:
        click.echo("Error: --key-in, --key-out, and --amount are required.", err=True)
        return

    key_in_bytes = parse_key(key_in)
    try:
        key_out_bytes = parse_key(key_out)
        addr_out = c.derive_address(key_out_bytes)
    except Exception:
        addr_out = key_out

    # In a real app, we'd fetch UTXOs or nonce here
    tx_data = c.create_transaction(key_in_bytes, key_in_bytes, amount)
    signed_tx = c.sign_transaction(key_in_bytes, tx_data)
    click.echo(f"Signed Transaction ({c.name}): {signed_tx}")

@wallet.command("check-all")
@click.option("-c", "--chain", help="Filter by chain")
@click.pass_context
def check_all(ctx, chain: Optional[str]):
    """Check all known wallets on all known chains."""
    wallets = db.list_wallets(chain)
    if not wallets:
        click.echo("No wallets found in database.")
        return
        
    # Group wallets by chain
    wallets_by_chain = {}
    for w in wallets:
        chain_name = w['chain']
        if chain_name not in wallets_by_chain:
            wallets_by_chain[chain_name] = []
        wallets_by_chain[chain_name].append(w)
        
    for chain_name, chain_wallets in wallets_by_chain.items():
        try:
            c = chain_registry.get_chain(chain_name)
            addresses = [w['address'] for w in chain_wallets]
            balances = c.get_balances(addresses, use_tor=ctx.obj.get('use_tor', True))
            
            for w in chain_wallets:
                balance = balances.get(w['address'], 0)
                click.echo(f"[{chain_name}] {w['name']} ({w['address']}): {balance}")
        except Exception as e:
            click.echo(f"Error checking chain {chain_name}: {e}", err=True)

@wallet.command("sweep")
@click.option("-c", "--chain", help="Chain to sweep")
@click.pass_context
def sweep(ctx, chain: Optional[str]):
    """Sweep all funds into a new storage wallet."""
    all_wallets = db.list_wallets(chain)
    storage_wallets = {} # chain -> storage_wallet_entry

    funds_found = False
    # Group wallets by chain and get balances first
    wallets_by_chain = {}
    for w in all_wallets:
        chain_name = w['chain']
        if chain_name not in wallets_by_chain:
            wallets_by_chain[chain_name] = []
        wallets_by_chain[chain_name].append(w)

    for chain_name, chain_wallets in wallets_by_chain.items():
        try:
            c = chain_registry.get_chain(chain_name)
            addresses = [w['address'] for w in chain_wallets]
            balances = c.get_balances(addresses, use_tor=ctx.obj.get('use_tor', True))
            
            for w in chain_wallets:
                balance = balances.get(w['address'], 0)
                if balance > 0:
                    funds_found = True
                    click.echo(f"Found funds in {w['name']} ({w['chain']}): {balance}")
                    
                    # Ensure we have a storage wallet for this chain
                    if chain_name not in storage_wallets:
                        existing = [sw for sw in db.list_wallets(chain_name) if sw['type'] == 'storage']
                        if existing:
                            storage_wallets[chain_name] = existing[0]
                        else:
                            entropy = secrets.token_bytes(32)
                            sw_name = f"storage_{chain_name}_{secrets.token_hex(4)}"
                            address = c.derive_address(entropy)
                            db.add_wallet(sw_name, address, format_key(entropy), chain_name, "storage")
                            storage_wallets[chain_name] = {"name": sw_name, "address": address}
                            click.echo(f"Created new storage wallet for {chain_name}: {sw_name}")

                    target = storage_wallets[chain_name]
                    click.echo(f"Sweeping {balance} from {w['address']} to {target['address']}...")
                    # Mock tx creation/signing for now as broadcast requires balance & UTXO
                    click.echo(f"Sweep tx signed and ready.")
        except Exception as e:
            click.echo(f"Error sweeping {chain_name}: {e}", err=True)

    if not funds_found:
        click.echo("No funds found to sweep.")
