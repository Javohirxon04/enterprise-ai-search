function FeatureCard({
  icon,
  title,
  description,
  color,
}) {
  return (
    <div
      className={`rounded-3xl border border-slate-800 bg-slate-900 p-8 transition duration-300 hover:scale-105 ${color}`}
    >
      <div className="text-5xl">

        {icon}

      </div>

      <h2 className="mt-6 text-2xl font-bold">

        {title}

      </h2>

      <p className="mt-4 text-slate-400">

        {description}

      </p>

    </div>
  );
}

export default FeatureCard;