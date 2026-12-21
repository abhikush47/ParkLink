export default function AdminLoading() {
  return (
    <div className="space-y-6 animate-pulse p-2">
      <div className="h-28 rounded-xl bg-slate-900/80 border border-slate-800" />
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="h-24 rounded-xl bg-slate-900/80 border border-slate-800" />
        <div className="h-24 rounded-xl bg-slate-900/80 border border-slate-800" />
        <div className="h-24 rounded-xl bg-slate-900/80 border border-slate-800" />
        <div className="h-24 rounded-xl bg-slate-900/80 border border-slate-800" />
      </div>
      <div className="h-72 rounded-xl bg-slate-900/80 border border-slate-800" />
    </div>
  );
}
