<script>
  import { onMount } from 'svelte';

  let source = '';
  let destination = '';
  let result = null;
  let error = '';
  let loading = false;

  async function calculateDistance() {
    error = '';
    result = null;

    if (!source.trim() || !destination.trim()) {
      error = 'Please enter both source and destination!';
      return;
    }

    loading = true;

    try {
      const response = await fetch('http://localhost:8000/api/distance', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ source, destination })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || 'Request failed');
      }

      result = data;
    } catch (err) {
      console.error(err);
      error = err.message || 'Failed to fetch';
    } finally {
      loading = false;
    }
  }
</script>

<style>
  main {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 100vh;
    font-family: system-ui, sans-serif;
    background: #f8f9ff;
  }

  h1 {
    font-size: 2rem;
    color: #4f46e5;
    margin-bottom: 0.5rem;
  }

  p {
    color: #555;
    margin-bottom: 1.5rem;
  }

  input {
    width: 300px;
    padding: 0.6rem;
    margin-bottom: 0.8rem;
    border: 1px solid #ccc;
    border-radius: 6px;
    font-size: 1rem;
  }

  button {
    background: #6366f1;
    color: white;
    font-weight: 600;
    padding: 0.8rem 1.5rem;
    border: none;
    border-radius: 6px;
    cursor: pointer;
    transition: 0.2s;
  }

  button:hover {
    background: #4f46e5;
  }

  .result {
    margin-top: 1.5rem;
    background: #e0f2fe;
    border: 1px solid #93c5fd;
    padding: 1rem 1.5rem;
    border-radius: 8px;
  }

  .error {
    margin-top: 1.5rem;
    background: #fee2e2;
    border: 1px solid #f87171;
    padding: 1rem 1.5rem;
    border-radius: 8px;
    color: #b91c1c;
  }
</style>

<main>
  <h1>Hasaan Tariq's Distance Calculator</h1>
  <p>Calculate the distance between any two places!</p>

  <input
    type="text"
    placeholder="Enter source (e.g., New York)"
    bind:value={source}
  />

  <input
    type="text"
    placeholder="Enter destination (e.g., Toronto)"
    bind:value={destination}
  />

  <button on:click={calculateDistance} disabled={loading}>
    {loading ? 'Calculating' : 'Calculate Distance'}
  </button>

  {#if result}
    <div class="result">
      <p><strong>Distance:</strong> {result.distance_km.toFixed(2)} km</p>
      <p><strong>From:</strong> {source}</p>
      <p><strong>To:</strong> {destination}</p>
    </div>
  {/if}

  {#if error}
    <div class="error"> {error}</div>
  {/if}
</main>
