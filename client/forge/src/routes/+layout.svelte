<script lang="ts">
	import "$lib/app.css";
	import favicon from '$lib/assets/favicon.svg';
	import Header from "$lib/components/Header.svelte";

	let { children } = $props();
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
	<link href="https://fonts.googleapis.com/css2?family=Roboto:ital,wght@0,100..900;1,100..900&display=swap" rel="stylesheet">
</svelte:head>

<Header />

<main>
{@render children()}
</main>

<style>
:global(body) {
	font-family: "Roboto", sans-serif;
}

main {
	display: flex;
	justify-content: center;
}
</style>
