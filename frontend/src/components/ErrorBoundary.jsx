import { Component } from "react";

class ErrorBoundary extends Component {
  constructor(props) {
    super(props);
    this.state = { hasError: false };
  }

  static getDerivedStateFromError() {
    return { hasError: true };
  }

  componentDidCatch(error, info) {
    console.error("Kutilmagan interfeys xatosi:", error, info);
  }

  handleReload = () => {
    this.setState({ hasError: false });
    window.location.href = "/";
  };

  render() {
    if (!this.state.hasError) {
      return this.props.children;
    }

    return (
      <div className="min-h-screen bg-slate-950 text-white flex items-center justify-center px-6">
        <div className="max-w-md rounded-2xl border border-slate-800 bg-slate-900 p-8 text-center">
          <div className="text-4xl mb-4">⚠️</div>

          <h1 className="text-xl font-bold mb-2">
            Nimadir noto'g'ri ketdi
          </h1>

          <p className="text-slate-400 mb-6">
            Sahifada kutilmagan xatolik yuz berdi. Iltimos, bosh sahifaga
            qaytib qayta urinib ko'ring.
          </p>

          <button
            onClick={this.handleReload}
            className="rounded-xl bg-blue-600 px-6 py-3 font-semibold hover:bg-blue-500 transition"
          >
            Bosh sahifaga qaytish
          </button>
        </div>
      </div>
    );
  }
}

export default ErrorBoundary;
