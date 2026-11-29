type ValidationErrorsProps = {
  errors?: string[];
};

export function ValidationErrors({ errors = [] }: ValidationErrorsProps) {
  if (!errors.length) {
    return (
      <section className="rounded-2xl border border-emerald-900 bg-emerald-950/30 p-4 text-sm text-emerald-100">
        <h3 className="font-semibold">Validation Feedback</h3>
        <p className="mt-2">Strategy payload is ready for backend validation.</p>
      </section>
    );
  }

  return (
    <section className="rounded-2xl border border-rose-900 bg-rose-950/30 p-4 text-sm text-rose-100">
      <h3 className="font-semibold">Validation Feedback</h3>
      <ul className="mt-2 list-disc space-y-1 pl-5">
        {errors.map((error) => (
          <li key={error}>{error}</li>
        ))}
      </ul>
    </section>
  );
}
