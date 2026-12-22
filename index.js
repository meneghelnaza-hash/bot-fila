const { Client, GatewayIntentBits, SlashCommandBuilder, REST, Routes, EmbedBuilder } = require('discord.js');

const client = new Client({ intents: [GatewayIntentBits.Guilds, GatewayIntentBits.GuildMessages, GatewayIntentBits.MessageContent] });

let stock = [];

client.on('ready', () => {
  console.log(`✅ TENSAI BOT ON!`);
});

client.on('interactionCreate', async interaction => {
  // /criar_stock
  if (interaction.isChatInputCommand() && interaction.commandName === 'criar_stock') {
    if (!interaction.member.permissions.has('Administrator')) return interaction.reply({ content: '❌ Só admin!', ephemeral: true });
    const nome = interaction.options.getString('espada');
    const preco = interaction.options.getNumber('preco');
    const qtd = interaction.options.getInteger('qtd') || 1;
    const foto = interaction.options.getString('foto');
    const descricao = interaction.options.getString('descricao') || 'Sem descrição';
    stock.push({ nome, preco, qtd, foto, descricao });
    const embed = new EmbedBuilder().setTitle(`✅ ${nome} adicionado!`).setDescription(descricao).setColor(0x00ff00).addFields({ name: 'Preço', value: `R$ ${preco}`, inline: true }, { name: 'Qtd', value: `${qtd}`, inline: true });
    if (foto) embed.setImage(foto);
    await interaction.reply({ embeds: [embed] });
  }

  // /stock
  if (interaction.isChatInputCommand() && interaction.commandName === 'stock') {
    if (stock.length === 0) return interaction.reply('📦 Stock vazio! Usa /criar_stock');
    await interaction.deferReply({ ephemeral: true });
    for (let i = 0; i < stock.length; i++) {
      const item = stock[i];
      const embed = new EmbedBuilder().setTitle(`${i+1}. ${item.nome} - R$ ${item.preco}`).setDescription(item.descricao).setColor(0x0099ff).addFields({ name: 'Qtd', value: `${item.qtd}`, inline: true });
      if (item.foto) embed.setImage(item.foto);
      await interaction.channel.send({ embeds: [embed] });
    }
    await interaction.editReply('📦 **Stock da KENSAI STORE:**');
  }

  // /remover_stock - pra tirar do stock
  if (interaction.isChatInputCommand() && interaction.commandName === 'remover_stock') {
    if (!interaction.member.permissions.has('Administrator')) return interaction.reply({ content: '❌ Só admin!', ephemeral: true });
    const numero = interaction.options.getInteger('numero');
    if (!stock[numero-1]) return interaction.reply({ content: '❌ Não tem esse número!', ephemeral: true });
    const removido = stock.splice(numero-1, 1)[0];
    await interaction.reply(`🗑️ ${removido.nome} removido do stock!`);
  }
});

client.login(process.env.TOKEN);

const rest = new REST({ version: '10' }).setToken(process.env.TOKEN);
(async()=>{
  const cmds = [
    new SlashCommandBuilder().setName('criar_stock').setDescription('Adicionar espada ao stock').addStringOption(o=>o.setName('espada').setDescription('Nome da espada').setRequired(true)).addNumberOption(o=>o.setName('preco').setDescription('Preço').setRequired(true)).addIntegerOption(o=>o.setName('qtd').setDescription('Qtd')).addStringOption(o=>o.setName('foto').setDescription('Link da foto')).addStringOption(o=>o.setName('descricao').setDescription('Descrição')).toJSON(),
    new SlashCommandBuilder().setName('stock').setDescription('Ver stock da loja').toJSON(),
    new SlashCommandBuilder().setName('remover_stock').setDescription('Remover do stock
