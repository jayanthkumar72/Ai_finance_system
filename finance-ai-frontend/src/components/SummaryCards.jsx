function Card({ title, value, subtitle }) {
  return (
    <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
      <p className="text-sm font-medium text-slate-500">{title}</p>
      <h3 className="mt-2 text-3xl font-bold text-slate-900">{value}</h3>
      {subtitle ? <p className="mt-2 text-sm text-slate-400">{subtitle}</p> : null}
    </div>
  );
}

function SummaryCards({ summary }) {
  const data = summary || {
    total_income: 0,
    total_expense: 0,
    balance: 0,
    transaction_count: 0
  };

  return (
    <section className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
      <Card title="Total Income" value={`₹ ${data.total_income ?? 0}`} />
      <Card title="Total Expense" value={`₹ ${data.total_expense ?? 0}`} />
      <Card title="Balance" value={`₹ ${data.balance ?? 0}`} />
      <Card
        title="Transactions"
        value={data.transaction_count ?? 0}
        subtitle="Total records"
      />
    </section>
  );
}

export default SummaryCards;